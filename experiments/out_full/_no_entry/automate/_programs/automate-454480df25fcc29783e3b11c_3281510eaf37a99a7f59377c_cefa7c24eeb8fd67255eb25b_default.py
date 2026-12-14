import math

import sand3d as s3d


def sliding_swivel_clamp():
    fixed_link = fixed_link_body()
    sliding_link = clamp(fixed_link, "sliding_link", x=-12.45, y=1.04, z=25.1, rx=90, rz=180)
    return s3d.assembly("sliding_swivel_clamp", fixed_link, sliding_link)


def clamp(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    body = s3d.at(sliding_link_body(name), on=frame_2)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-8.4, 8.4))
    s3d.joint(f"{name}_spin", body, frame_2, kind="continuous")
    return body


def fixed_link_body():
    piece = s3d.transform(clamp_link("clamp_link_1"), x=12.61, y=0.04, z=25.1)
    return s3d.group("fixed_link", piece)


def sliding_link_body(name):
    piece = s3d.transform(clamp_link(f"{name}_piece"), x=-1, z=-0.06, ry=90, rz=-90)
    return s3d.group(name, piece)


def clamp_link(
    name,
    thickness=14.88,
    length=84,
    height=40.5,
    band=11.5,
    outer_d=24,
    bore_d=15.25,
    fork_pitch=15.75,
    wall=7,
    arm_width=7.5,
    tip_bore=8,
    relief_length=8,
):
    core = s3d.at(
        s3d.extrude(name, s3d.rect(thickness * 2, height, r=tip_bore), band, both=True),
        rx=90,
        x=-thickness / 2,
        y=-1.75,
    )
    core = s3d.intersect(core, s3d.extrude("clip", s3d.rect(thickness, length), height, both=True))
    gap = s3d.at(
        s3d.extrude("channel", s3d.rect(thickness * 2, height - 2 * wall), band + 0.5, both=True),
        rx=90,
        x=-thickness,
        y=-1.75,
    )
    s3d.cut(core, gap)
    tail = half_tube(
        "tail",
        outer_d,
        bore_d,
        length / 2 - band / 2 - 1.75,
        -(length / 2 + band / 2 + 1.75) / 2,
        0,
        thickness,
        arm_width,
    )
    upper = half_tube("fork", 23.28, bore_d, 38, 23, fork_pitch / 2, thickness, arm_width)
    core = s3d.join(core, tail, upper, s3d.transform(s3d.copy(upper), mirror="z"))
    bridge = half_tube("bridge", bore_d + 0.5, tip_bore, 15, 34.5, fork_pitch / 2, thickness, arm_width)
    s3d.join(
        core,
        bridge,
        s3d.transform(s3d.copy(bridge), mirror="z"),
        half_tube("tail_bridge", bore_d + 0.5, tip_bore, 15, -34.5, 0, thickness, arm_width),
    )
    bore_frames = s3d.grid(2, 1, fork_pitch, on=s3d.Frame((-thickness / 2, 27, 0), normal=(0, 1, 0), up=(1, 0, 0)))
    s3d.hole(core, bore_d, on=bore_frames, depth=23)
    s3d.hole(core, 17.25, on=bore_frames, depth=10)
    recess = s3d.at(
        s3d.extrude("septum_recess", s3d.rect(thickness, 13), fork_pitch / 2, both=True),
        x=-thickness / 2 - 2.81,
        y=10.5,
    )
    s3d.cut(core, recess)
    core = tip_relief(core, thickness, fork_pitch, relief_length)
    core = link_windows(core, thickness, fork_pitch)
    s3d.hole(core, 3, on=s3d.Frame((thickness / 2, 1, 0), normal=(1, 0, 0)), csk=(5, 90))
    return core


def half_tube(name, diameter, bore, length, y, z, thickness, width):
    tube = s3d.extrude(name, s3d.circle(diameter), length, both=True)
    s3d.hole(tube, bore)
    tube = s3d.at(tube, rx=90, x=-thickness / 2, y=y, z=z)
    clip = s3d.at(
        s3d.extrude("half", s3d.rect(width, length), diameter, both=True),
        x=(width - thickness) / 2,
        y=y,
        z=z,
    )
    return s3d.intersect(tube, clip)


def tip_relief(ob, thickness, pitch, relief_length):
    pos = s3d.grid(2, 1, pitch, on=s3d.Frame((-thickness / 2, 37, 0), normal=(0, 1, 0), up=(1, 0, 0)))
    s3d.hole(ob, 13, on=pos, depth=5)
    s3d.hole(ob, 16, on=s3d.Frame((-thickness / 2, -17, 0), normal=(0, 1, 0)), depth=10)
    s3d.hole(ob, 15.25, on=s3d.Frame((-thickness / 2, -32.5, 0), normal=(0, 1, 0)), depth=4)
    tool = relief_tool(thickness, 18.29, relief_length, 34.5, pitch / 2)
    s3d.cut(ob, tool, s3d.transform(s3d.copy(tool), mirror="z"))
    return s3d.cut(ob, relief_tool(thickness, 19, relief_length, -34.5, 0))


def relief_tool(thickness, diameter, length, y, z):
    tool = s3d.extrude("groove", s3d.circle(thickness * 2), length, both=True)
    s3d.hole(tool, diameter)
    tool = s3d.at(tool, rx=90, x=-thickness / 2, y=y, z=z)
    clip = s3d.at(
        s3d.extrude("groove_limit", s3d.rect(thickness, length), thickness * 2, both=True),
        x=-thickness / 2 - 0.94,
        y=y,
        z=z,
    )
    return s3d.intersect(tool, clip)


def link_windows(ob, thickness, pitch):
    tool = s3d.at(s3d.extrude("window", s3d.rect(8.5, 10), thickness * 2, both=True), ry=90, y=22, z=pitch / 2)
    neck = s3d.at(s3d.extrude("neck", s3d.rect(3.5, 13), thickness * 2, both=True), ry=90, y=10.5, z=pitch / 2)
    s3d.cut(
        ob,
        tool,
        s3d.transform(s3d.copy(tool), mirror="z"),
        neck,
        s3d.transform(s3d.copy(neck), mirror="z"),
    )
    tool = s3d.at(s3d.extrude("tail_window", s3d.rect(6, 10), thickness * 2, both=True), ry=90, y=-22)
    neck = s3d.at(s3d.extrude("tail_neck", s3d.rect(3, 12), thickness * 2, both=True), ry=90, y=-11)
    return s3d.cut(ob, tool, neck)
