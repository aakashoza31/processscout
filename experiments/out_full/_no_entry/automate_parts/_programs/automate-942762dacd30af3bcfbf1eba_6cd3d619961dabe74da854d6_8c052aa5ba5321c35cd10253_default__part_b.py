import math

import sand3d as s3d


def part_b_alone():
    b0 = part_b_body()
    return s3d.assembly("part_b_alone", b0)


def part_b_body():
    return s3d.group(
        "part_b_body",
        s3d.transform(part_b("part_b"), x=0, y=0, z=545.66, rx=0, ry=0, rz=0),
    )


def part_b(
    name,
    width=1143,
    length=5080,
    height=1091.32,
    deck=216.34,
    recess=-164.66,
    notch_start=-308.86,
    notch_end=254,
    channel_start=1218.16,
    channel_width=762,
    end_radius=381,
    rear_radius=254,
    bore=127,
):
    floor = -height / 2
    rear_y = -length / 2 + rear_radius
    rear_z = -397.16
    outline = s3d.poly(
        [
            (-length / 2, floor),
            (length / 2 - end_radius, floor),
            s3d.arc(center=(length / 2 - end_radius, recess), r=end_radius, start=270, end=360),
            (length / 2, deck),
            (notch_end, deck),
            (notch_end, recess),
            (notch_start, recess),
            (notch_start, deck),
            (-width / 2, deck),
            (rear_y, rear_z + rear_radius),
            s3d.arc(center=(rear_y, rear_z), r=rear_radius, start=100, end=180),
            (-length / 2, floor),
        ]
    )
    base = s3d.at(s3d.extrude(name, outline, width, both=True), rx=90, rz=90)
    base = end_channel(
        base, width=channel_width, start=channel_start, end=length / 2, bottom=recess, top=deck
    )
    s3d.join(base, raised_hook(width=channel_width, top=height / 2))
    transverse_bores(
        base, diameter=bore, pitch=length / 2 + bore, x=width / 2, y=bore / 2, z=recess - bore
    )
    return base


def end_channel(ob, width, start, end, bottom, top):
    tool = s3d.at(
        s3d.box("channel", width, end - start, top - bottom), y=(end + start) / 2, z=bottom
    )
    return s3d.cut(ob, tool)


def raised_hook(width, top):
    profile = s3d.poly(
        [
            (-1850, -100),
            (-1880, 90),
            (-1425, 170),
            (-1395, 330),
            (-1910, 240),
            (-1945, 445),
            (-1370, top),
            (-1270, 0),
        ]
    )
    return s3d.at(s3d.extrude("hook", profile, width, both=True), rx=90, rz=90)


def transverse_bores(ob, diameter, pitch, x, y, z):
    frame = s3d.Frame((x, y, z), normal=(1, 0, 0), up=(0, 0, 1))
    return s3d.hole(ob, diameter, on=s3d.grid(2, 1, pitch, on=frame))
