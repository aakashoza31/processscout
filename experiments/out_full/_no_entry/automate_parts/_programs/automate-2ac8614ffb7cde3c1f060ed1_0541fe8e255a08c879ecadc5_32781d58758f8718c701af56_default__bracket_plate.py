import math

import sand3d as s3d


def bracket_plate_alone():
    b0 = bracket_plate_body()
    return s3d.assembly("bracket_plate_alone", b0)


def bracket_plate_body():
    return s3d.group(
        "bracket_plate_body",
        s3d.transform(bracket_plate("bracket_plate"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def bracket_plate(
    name,
    width=90,
    depth=90,
    thickness=15,
    bore=24,
    small_bore=5,
    channel_width=60,
    channel_start=-15,
    bore_y=-23,
    rail_width=10,
    drill_depth=7.5,
    drill_y=8.26,
    end_drill_y=39.91,
):
    plate = s3d.extrude(name, s3d.rect(width, depth), thickness, both=True)
    channel_length = depth / 2 - channel_start
    plate = channel_cut(plate, channel_width, channel_length, channel_start, thickness)
    rail = s3d.at(
        s3d.extrude("rail", s3d.rect(rail_width, channel_length), thickness / 3, both=True),
        x=channel_width / 2 - rail_width / 2,
        y=channel_start + channel_length / 2,
    )
    other_rail = s3d.transform(s3d.copy(rail), mirror="x")
    plate = s3d.join(plate, rail, other_rail)
    plate = s3d.hole(plate, bore, on=(0, bore_y))
    plate = radial_drills(plate, width, depth, small_bore, drill_depth, drill_y, end_drill_y)
    return plate


def channel_cut(plate, width, length, start, thickness):
    tool = s3d.at(
        s3d.extrude("channel", s3d.rect(width, length), thickness * 2, both=True),
        y=start + length / 2,
    )
    return s3d.cut(plate, tool)


def radial_drills(plate, width, depth, diameter, drill_depth, first_y, second_y):
    plate = s3d.hole(
        plate, diameter, on=s3d.Frame((width / 2, first_y, 0), normal=(1, 0, 0)), depth=drill_depth
    )
    plate = s3d.hole(
        plate, diameter, on=s3d.Frame((width / 2, second_y, 0), normal=(1, 0, 0)), depth=drill_depth
    )
    return s3d.hole(
        plate, diameter, on=s3d.Frame((0, -depth / 2, 0), normal=(0, -1, 0)), depth=depth / 2
    )
