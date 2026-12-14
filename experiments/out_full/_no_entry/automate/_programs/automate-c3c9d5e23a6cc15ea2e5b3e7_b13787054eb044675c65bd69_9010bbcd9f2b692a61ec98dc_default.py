import math
import sand3d as s3d


def hex_bolt_nut_assembly():
    bolt_shank = bolt_shank_body()
    moving_nut = nut(bolt_shank, "moving_nut", x=0.02, y=-13.99, z=50.82, rx=90)
    return s3d.assembly("hex_bolt_nut_assembly", bolt_shank, moving_nut)


def nut(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_nut = s3d.at(moving_nut_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_nut, frame, kind="prismatic", range=(-64.3, 45.4))
    s3d.joint(f"{name}_spin", moving_nut, frame, kind="continuous")
    return moving_nut


def bolt_shank_body():
    hex_bolt_piece = hex_bolt("bolt_shank_piece")
    s3d.transform(hex_bolt_piece, x=0.02, y=-0.02, z=50.82, rx=0, ry=0, rz=0)
    return s3d.group("bolt_shank", hex_bolt_piece)


def moving_nut_body(name):
    hex_nut_piece = hex_nut(f"{name}_piece")
    s3d.transform(hex_nut_piece, x=0, y=0, z=-4.51, rx=-90, ry=0, rz=0)
    return s3d.group(name, hex_nut_piece)


def hex_bolt(
    name,
    shaft_d=50.8,
    shaft_l=132.08,
    head_d=117.32,
    head_l=25.4,
    pitch=15.875,
    thread_d=66.04,
    bevel=5.08,
):
    head_y = shaft_l / 2 + head_l / 2 - 8.89
    head_bottom = head_y - head_l / 2
    tip_y = head_bottom - shaft_l - 7.62
    core = s3d.at(s3d.cylinder(name, shaft_d, head_bottom - tip_y - bevel / 2), rx=-90, y=tip_y + bevel / 2)
    threads = bolt_thread(shaft_d, thread_d, pitch, shaft_l - pitch / 2, bevel)
    threads = s3d.at(threads, rx=-90, y=tip_y + pitch / 2 - bevel / 4)
    tip = s3d.at(s3d.cone("tip", shaft_d - bevel, bevel / 2, d2=shaft_d), rx=-90, y=tip_y)
    neck = s3d.at(s3d.cone("neck", shaft_d, bevel, d2=shaft_d + 2 * bevel), rx=-90, y=head_bottom - bevel)
    head = s3d.at(s3d.extrude("head", s3d.polygon(6, head_d), head_l, both=True), rx=90, y=head_y)
    s3d.chamfer(head, bevel, edges="top bottom", angle=45)
    return s3d.join(core, threads, tip, neck, head)


def bolt_thread(root, major, pitch, length, crest):
    height = (major - root) / 2
    profile = s3d.poly(
        [
            (-height / 2, -crest / 2),
            (height / 2 + crest / 4, -crest * 0.75),
            (height / 2 + crest / 4, crest * 0.75),
            (-height / 2, crest / 2),
        ]
    )
    return s3d.sweep("thread", profile, s3d.helix((root + major) / 2, pitch, length), frenet=True)


def hex_nut(
    name,
    across_corners=117.4,
    length=50.8,
    bore_d=50.8,
    counter_d=66.04,
    bevel=5,
    axis_y=0.79,
    pitch=15.875,
    flank=10,
    root_width=5.08,
):
    blank = s3d.extrude(name, s3d.polygon(6, across_corners), length, both=True)
    s3d.chamfer(blank, bevel, edges="top bottom")
    bore(blank, bore_d, counter_d, length, pitch, flank, root_width)
    return s3d.at(blank, rx=90, y=axis_y)


def bore(blank, diameter, counter_d, length, pitch, flank, root_width):
    s3d.hole(blank, diameter)
    depth = (counter_d - diameter) / 2
    inner_r = diameter / 2 - depth / 2
    crest_width = root_width + 3 * depth * math.tan(math.radians(flank))
    outer_angle = 180 * root_width / pitch
    inner_angle = 180 * crest_width / pitch
    profile = s3d.poly(
        [
            s3d.arc(r=counter_d / 2, start=-outer_angle, end=outer_angle),
            (
                inner_r * math.cos(math.radians(inner_angle)),
                inner_r * math.sin(math.radians(inner_angle)),
            ),
            s3d.arc(r=inner_r, start=inner_angle, end=-inner_angle),
        ]
    )
    height = length + 2 * pitch
    tool = s3d.extrude("groove", profile, height, twist=360 * height / pitch)
    s3d.at(tool, z=-height / 2 + length / 8)
    s3d.cut(blank, tool)
