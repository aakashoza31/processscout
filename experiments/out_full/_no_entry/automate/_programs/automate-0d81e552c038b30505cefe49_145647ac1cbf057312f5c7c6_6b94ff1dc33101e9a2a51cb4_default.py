import math
import sand3d as s3d


def passive_linear_guide():
    passivemount = passivemount_body()
    carriage = sliding_carriage(passivemount, "carriage", x=-28.26, y=-20.96, z=111.58)
    sliding_rod = rod(carriage, "sliding_rod", x=56.6, z=97.75)
    return s3d.assembly("passive_linear_guide", passivemount, carriage, sliding_rod)


def sliding_carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    carriage = s3d.at(carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", carriage, frame, kind="prismatic", range=(-61.6, 298.4))
    return carriage


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_rod = s3d.at(sliding_rod_body(name), on=frame)
    s3d.joint(f"{name}_slide", sliding_rod, frame, kind="prismatic", range=(-40, 40))
    return sliding_rod


def passivemount_body():
    guide_rod_1 = s3d.transform(tube("guide_rod_1_piece", bore=6, d=8, length=400), x=-28.26, y=-20.96, z=210)
    forked_mount_piece = s3d.transform(forked_mount("forked_mount_piece"), x=0.04, y=-0.04, z=17.5, rx=90)
    return s3d.group("passivemount_body", guide_rod_1, forked_mount_piece)


def carriage_body(name):
    carriage_block_piece = s3d.transform(carriage_block(f"{name}_carriage_block"), x=28.3, y=0.3, z=-25)
    linear_bushing_1 = s3d.transform(tube(f"{name}_linear_bushing_1", bore=8, d=15, length=24), x=56.6, z=-12)
    linear_bushing_2 = s3d.transform(tube(f"{name}_linear_bushing_2", bore=8, d=15, length=24), z=-12)
    toothed_mount_plate_piece = s3d.transform(
        toothed_mount_plate(f"{name}_toothed_mount_plate"), x=29.29, y=4, z=-25, ry=90, rz=90
    )
    return s3d.group(name, carriage_block_piece, linear_bushing_1, linear_bushing_2, toothed_mount_plate_piece)


def sliding_rod_body(name):
    piece = tube(f"{name}_piece", bore=6, d=8, length=400)
    return s3d.group(name, piece)


def tube(name, d, length, bore):
    ob = s3d.extrude(name, s3d.circle(d), length, both=True)
    s3d.hole(ob, bore)
    return s3d.at(ob)


def carriage_block(name, w=80, d=20, h=50, bore_d=15.4, spacing=56.6, notch_h=10):
    profile = s3d.poly(
        [
            (-w / 2, -d / 2),
            (w / 2, -d / 2),
            (w / 2, d / 2),
            (w / 4, d / 2),
            (w / 4, -d / 2 + notch_h),
            (-w / 4, -d / 2 + notch_h),
            (-w / 4, d / 2),
            (-w / 2, d / 2),
        ]
    )
    block = s3d.extrude(name, profile, h, both=True)
    s3d.hole(block, bore_d, on=s3d.grid(2, 1, spacing), depth=h)
    return block


def forked_mount(
    name,
    width=84.6,
    depth=35,
    height=69.83,
    shoulder_d=28,
    shoulder_x=28.3,
    notch_d=20,
    notch_x=41.34,
    notch_z=0.77,
    foot_d=12.7,
    foot_x=35.02,
    foot_z=-28.56,
    bridge_z=8.91,
    bore_y=2.93,
):
    top = height / 2
    shoulder_z = top - shoulder_d / 2
    tangent = math.degrees(math.atan2(notch_z - shoulder_z, notch_x - shoulder_x))
    lean = 20
    foot_r = foot_d / 2
    outline = s3d.poly(
        [
            (0, top),
            (shoulder_x, top),
            s3d.arc(center=(shoulder_x, shoulder_z), r=shoulder_d / 2, start=90, end=tangent),
            s3d.arc(center=(notch_x, notch_z), r=notch_d / 2, start=tangent + 180, end=180 + lean),
            (foot_x + foot_r * math.cos(math.radians(lean)), foot_z + foot_r * math.sin(math.radians(lean))),
            s3d.arc(center=(foot_x, foot_z), r=foot_r, start=lean, end=lean - 180),
            (24, -14),
            (19, 6),
            (15.3, bridge_z),
            (0, bridge_z),
        ]
    )
    half = s3d.at(s3d.extrude(name, outline, depth, both=True), rx=90)
    part = s3d.join(half, s3d.transform(s3d.copy(half), mirror="x"))
    mount_holes(part, shoulder_x, shoulder_z, depth)
    bridge_bore(part, top, bridge_z, bore_y)
    return part


def mount_holes(part, pitch_half, height, depth):
    frame = s3d.Frame((0, depth / 2, height), normal=(0, 1, 0))
    s3d.hole(part, 8, on=s3d.grid(2, 1, 2 * pitch_half, on=frame), depth=25)


def bridge_bore(part, top, bottom, y):
    s3d.hole(part, 14, on=s3d.Frame((0, y, top)), depth=top - bottom)
    s3d.hole(part, 16.5, on=s3d.Frame((0, y, top)), depth=5)
    s3d.hole(part, 16.5, on=s3d.Frame((0, y, top - 6)), depth=7.29)
    s3d.hole(part, 19.37, on=s3d.Frame((0, y, 20.18)), depth=20.18 - bottom, csk=(22.24, 90))
    tool = s3d.at(s3d.box("back recess", 33, 35 / 2 - y - 1, 15), y=(y + 1 + 35 / 2) / 2, z=bottom)
    s3d.cut(part, tool)


def toothed_mount_plate(name, w=50, d=34, t=8, corner=5, channel=9.5, bore=5.6, tooth=1.36, pitch=2, teeth=7):
    floor = t / 4
    plate = s3d.extrude(name, s3d.rect(w, d, r=corner), t, both=True)
    plate = channel_pockets(plate, w, t, floor, corner, channel)
    s3d.hole(plate, bore, on=s3d.grid(2, 2, w - 2 * corner, d - 2 * (corner + 1)))
    rack = toothed_rack("rack", pitch, teeth, tooth, pitch, t - floor)
    rack = s3d.at(rack, z=-t / 2 + floor)
    twin = s3d.transform(s3d.copy(rack), mirror="x")
    return s3d.join(plate, rack, twin)


def channel_pockets(plate, w, t, floor, corner, channel):
    end = -corner
    outer = -w / 2 + corner
    flare = 2 * corner
    profile = s3d.poly(
        [
            (-w, flare),
            (-w / 2, flare),
            s3d.arc(center=(outer, flare), r=corner, start=180, end=270),
            (end, channel / 2),
            s3d.arc(center=(end, 0), r=channel / 2, start=90, end=-90),
            (outer, -corner),
            s3d.arc(center=(outer, -flare), r=corner, start=90, end=180),
            (-w, -flare),
        ]
    )
    cutter = s3d.at(s3d.extrude("channel", profile, t - floor), z=-t / 2 + floor)
    twin = s3d.transform(s3d.copy(cutter), mirror="x")
    return s3d.cut(plate, cutter, twin)


def toothed_rack(name, start, count, tooth, pitch, height):
    center = start + (count - 1) * pitch / 2
    stem = s3d.at(s3d.extrude(name, s3d.slot((count - 1) * pitch + tooth, tooth), height), x=center)
    lobes = s3d.at(s3d.cylinder("lobes", tooth, height), on=s3d.grid(count, 2, pitch, tooth).move(x=center))
    return s3d.join(stem, lobes)
