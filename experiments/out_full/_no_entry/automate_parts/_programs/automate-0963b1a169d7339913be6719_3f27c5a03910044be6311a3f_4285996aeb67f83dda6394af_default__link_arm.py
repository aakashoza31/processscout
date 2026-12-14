import math

import sand3d as s3d


def link_arm_alone():
    b0 = link_arm_body()
    return s3d.assembly("link_arm_alone", b0)


def link_arm_body():
    return s3d.group(
        "link_arm_body",
        s3d.transform(link_arm("link_arm"), x=0, y=0, z=86.24, rx=0, ry=0, rz=0),
    )


def link_arm(name, width=30, depth=30, height=170, end_pitch=140, corner=5, bore=10.5):
    end = end_pitch / 2
    shoulder = 57.47
    neck = 45
    arm = s3d.loft(
        name,
        s3d.station(-end + corner / 10, width, depth, n=4),
        s3d.station(-shoulder, width, depth, n=4),
        s3d.station(neck, width - corner, depth - 4 * corner, n=4),
        s3d.station(end - corner / 10, width - corner / 10, depth - 4 * corner, n=4),
    )
    cap = round_end("upper", width, depth - 4 * corner, end)
    foot = round_end("lower", width, depth, -end)
    arm = s3d.join(arm, cap, foot)
    arm = web_opening(arm, top=30.85, bottom=-42.18, small=3.22, large=19, width=width)
    arm = s3d.hole(arm, bore, on=s3d.Frame((0, -depth / 2, end), (0, -1, 0)))
    arm = s3d.hole(arm, bore, on=s3d.Frame((0, -depth / 2, -end), (0, -1, 0)))
    arm = s3d.hole(arm, width, on=s3d.Frame((0, corner, -end), (0, 1, 0)), depth=2 * corner)
    return arm


def round_end(name, diameter, length, z):
    return s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90, z=z)


def web_opening(arm, top, bottom, small, large, width):
    outline = s3d.poly(
        [
            (-large / 2, bottom),
            s3d.arc(center=(0, bottom), r=large / 2, start=180, end=360),
            (small / 2, top),
            s3d.arc(center=(0, top), r=small / 2, start=0, end=180),
        ]
    )
    tool = s3d.at(s3d.extrude("web opening", outline, width + 2, both=True), rx=90, rz=90)
    return s3d.cut(arm, tool)
