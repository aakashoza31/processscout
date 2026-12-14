import math

import sand3d as s3d


def part_a_alone():
    b0 = part_a_body()
    return s3d.assembly("part_a_alone", b0)


def part_a_body():
    return s3d.group(
        "part_a_body",
        s3d.transform(part_a("part_a"), x=0, y=0, z=74.61, rx=0, ry=0, rz=0),
    )


def part_a(name, w=396.88, t=12.7, h=149.23, fin_pitch=11.1125, fin_thickness=2.54, fin_angle=25):
    frame = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    frame = round_border(frame, w, h, t)
    s3d.pocket(frame, s3d.rect(w - 4 * t, h - 4 * t), on=frame.face("top"))
    fin_h = 6 * t
    top = h / 2 - 2 * t
    web = s3d.extrude("web", s3d.poly([(-t / 2, -t / 2), (t / 2, -t / 2), (0, t / 2)]), fin_h)
    s3d.join(frame, s3d.at(web, rx=90, y=top))
    frame = add_slats(
        frame, w / 2 - 2 * t - 4 * fin_pitch, top, fin_h, t, fin_thickness, fin_pitch, fin_angle
    )
    return s3d.transform(s3d.at(frame, rx=90), mirror="y")


def add_slats(ob, center, top, length, depth, thickness, pitch, angle):
    lean = depth / 2 * math.tan(math.radians(angle))
    half_width = thickness / 2 / math.cos(math.radians(angle))
    profile = s3d.poly(
        [
            (-half_width - lean, -depth / 2),
            (half_width - lean, -depth / 2),
            (half_width + lean, depth / 2),
            (-half_width + lean, depth / 2),
        ]
    )
    fin = s3d.at(s3d.extrude("slat", profile, length), rx=90)
    fins = s3d.at(fin, on=s3d.grid(7, 1, pitch).move(x=-center, y=top))
    half = s3d.join(fins[0], fins[1:])
    return s3d.join(ob, half, s3d.transform(s3d.copy(half), mirror="x"))


def round_border(ob, w, h, t):
    profile = s3d.poly(
        [
            (w / 2 - t, -t / 2),
            s3d.arc(center=(w / 2 - t, t / 2), r=t, start=270, end=360),
            (w / 2, -t / 2),
        ]
    )
    tool = s3d.at(s3d.extrude("edge_round", profile, h, both=True), rx=90)
    s3d.cut(ob, tool, s3d.transform(s3d.copy(tool), mirror="x"))
    profile = s3d.poly(
        [
            (h / 2 - t, -t / 2),
            s3d.arc(center=(h / 2 - t, t / 2), r=t, start=270, end=360),
            (h / 2, -t / 2),
        ]
    )
    tool = s3d.at(s3d.extrude("edge_round", profile, w, both=True), rx=90, rz=90)
    return s3d.cut(ob, tool, s3d.transform(s3d.copy(tool), mirror="y"))
