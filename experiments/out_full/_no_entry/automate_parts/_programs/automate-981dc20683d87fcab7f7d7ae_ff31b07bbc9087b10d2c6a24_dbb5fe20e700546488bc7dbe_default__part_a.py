import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=2.36, rx=0, ry=0, rz=0),
    )


def part_a(
    name,
    w=103.59,
    d=38.1,
    t=4.72,
    end_x=42.27,
    end_y=-5.21,
    root_x=30.76,
    curve_r=76.915,
    slot_d=2.36,
    hub_d=4.75,
    tooth_d=1.59,
    tooth_pitch=3.29,
):
    # Junctions of the straight blade edges and the circular end contours.
    outline = s3d.poly(
        [
            (-w / 2, 0),
            (-w / 2 + 9.5, 9.5),
            (-1.1, d / 2),
            (10.2, 14),
            s3d.arc(center=(36.22, 86.25), r=curve_r, start=250.23, end=274.51),
            (end_x, 9.57),
            (w / 2, -5.21),
            (w / 2, -13.92),
            s3d.arc(center=(35.45, 9.32), r=28.405, start=305.12, end=260.5),
            (root_x, -d / 2),
            (root_x, -2.38),
            s3d.tangent_arc((28.38, 0)),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    plate = horseshoe(plate, end_x, end_y, slot_d, hub_d)
    plate = serrations(plate, tooth_d, tooth_pitch)
    return plate


def horseshoe(plate, x, y, width, bore):
    radius = (15.14 + 10.41) / 4
    path = s3d.arc(center=(x, y), r=radius, start=10, end=180)
    s3d.pocket(plate, s3d.stroke(path, width))
    s3d.hole(plate, width, on=(x - radius, y))
    s3d.hole(plate, width, on=(48.56, -4.1))
    s3d.hole(plate, bore, on=(x, y))
    return plate


def serrations(plate, diameter, pitch):
    frame = s3d.Frame((3.1, 13.1, 0)).turn(rz=-38.5)
    frames = s3d.grid(3, 1, pitch, on=frame)
    s3d.hole(plate, diameter, on=frames)
    tool = s3d.extrude("tooth_opening", s3d.rect(diameter, pitch * 2), 10, both=True)
    tool = s3d.at(tool, y=pitch, rz=0)
    tools = s3d.at(tool, on=frames)
    return s3d.cut(plate, tools)
