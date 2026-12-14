import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=15.2, rx=0, ry=0, rz=0),
    )


def part_a(name, w=54.61, d=8.89, h=29.21, t=2.54, slope=4.33, bore=5.08, radius=14.2, blend=0.635):
    top = h / 2
    shoulder = 12.0
    outline = s3d.poly(
        [
            (-w / 2, top),
            (w / 2, top),
            (w / 2 - slope, -top + blend),
            (shoulder, -top + t),
            s3d.arc(center=(0, -top + radius), r=radius, start=308.8, end=231.2),
            (-shoulder, -top + t),
            (-w / 2 + slope, -top + blend),
        ]
    )
    plate = s3d.at(s3d.extrude(name, outline, d), rx=90, y=d / 2)
    plate = return_cavity(plate, w, d, h, t, slope)
    plate = windows(plate, d, bore, blend)
    plate = s3d.soften(plate, blend)
    return s3d.transform(plate, y=0.2245, z=0.58)


def return_cavity(ob, w, d, h, t, slope):
    edge = w / 2 - slope / 2
    profile = s3d.poly(
        [
            (-slope, -d),
            (-slope, d / 2 - t),
            (edge - t * 3, d / 2 - t),
            (edge - t * 2, d / 2 - t),
            (edge - t * 4.5, -d / 2),
            (edge - t * 4.5, -d),
        ]
    )
    tool = s3d.at(s3d.extrude("back cavity", profile, h * 2, both=True), ry=8.5)
    twin = s3d.transform(s3d.copy(tool), mirror="x")
    return s3d.cut(ob, tool, twin)


def windows(ob, d, bore, blend):
    a = bore / 4
    upper = s3d.poly([(2 * a, 12.065), (13.3, 12.065), (12.0, 4.0)], fillet=blend)
    lower = s3d.poly([(a, 9.9), (a, 3.5), (10.8, 2.8)], fillet=blend)
    low_outer = s3d.poly([(3.5, -0.5), (11.3, -0.5), (10.0, -7.6)], fillet=blend)
    low_inner = s3d.poly([(a, -3.2), (a, -9.43), (9.0, -9.43)], fillet=blend)
    for profile in (upper, lower, low_outer, low_inner):
        tool = s3d.at(s3d.extrude("window", profile, d * 2, both=True), rx=90)
        twin = s3d.transform(s3d.copy(tool), mirror="x")
        ob = s3d.cut(ob, tool, twin)
    ob = s3d.hole(ob, bore, on=s3d.Frame(origin=(0, d / 2, 0), normal=(0, 1, 0)))
    return s3d.hole(ob, bore / 2, on=s3d.Frame(origin=(0, d / 2, 12.065), normal=(0, 1, 0)))
