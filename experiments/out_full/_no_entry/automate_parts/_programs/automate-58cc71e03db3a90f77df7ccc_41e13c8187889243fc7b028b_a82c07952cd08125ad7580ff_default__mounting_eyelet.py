import math

import sand3d as s3d


def mounting_eyelet_alone():
    b0 = mounting_eyelet_body()
    return s3d.assembly("mounting_eyelet_alone", b0)


def mounting_eyelet_body():
    return s3d.group(
        "mounting_eyelet_body",
        s3d.transform(mounting_eyelet("mounting_eyelet"), x=0, y=0, z=7.63, rx=0, ry=0, rz=0),
    )


def mounting_eyelet(
    name,
    width=9.53,
    thick=3.18,
    height=15.27,
    bore_d=5,
    stem_d=4.75,
    stem_length=4.72,
    eye_z=2.87,
    shoulder_x=7.84,
    shoulder_z=-2.54,
    notch_d=1.02,
):
    bottom = -height / 2
    shoulder_bottom = bottom + stem_length
    radius = width / 2
    angle = math.degrees(math.atan2(eye_z - shoulder_z, shoulder_x))
    neck_x = shoulder_x - radius
    outline = s3d.poly(
        [
            s3d.arc(center=(0, eye_z), r=radius, start=-angle, end=180 + angle),
            s3d.arc(center=(-shoulder_x, shoulder_z), r=radius, start=angle, end=0),
            (-neck_x, shoulder_bottom),
            (neck_x, shoulder_bottom),
            (neck_x, shoulder_z),
            s3d.arc(center=(shoulder_x, shoulder_z), r=radius, start=180, end=180 - angle),
        ]
    )
    eye = s3d.at(s3d.extrude(name, outline, thick, both=True), rx=90)
    stem = s3d.at(s3d.cylinder("stem", stem_d, stem_length), z=bottom)
    clip = s3d.at(s3d.box("flats", width, thick, stem_length), z=bottom)
    stem = s3d.intersect(stem, clip)
    eye = s3d.join(eye, stem)
    eye = s3d.hole(eye, bore_d, on=s3d.Frame((0, 0, eye_z), normal=(0, 1, 0)))
    return edge_notches(eye, notch_d, stem_length, shoulder_bottom - notch_d / 2)


def edge_notches(ob, diameter, spacing, height):
    return s3d.hole(
        ob, diameter, on=s3d.grid(2, 1, spacing, on=s3d.Frame((0, 0, height), normal=(0, 1, 0)))
    )
