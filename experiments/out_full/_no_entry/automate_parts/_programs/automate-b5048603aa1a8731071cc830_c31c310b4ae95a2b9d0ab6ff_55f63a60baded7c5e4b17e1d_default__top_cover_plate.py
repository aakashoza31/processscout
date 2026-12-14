import math

import sand3d as s3d


def top_cover_plate_alone():
    b0 = top_cover_plate_body()
    return s3d.assembly("top_cover_plate_alone", b0)


def top_cover_plate_body():
    return s3d.group(
        "top_cover_plate_body",
        s3d.transform(top_cover_plate("top_cover_plate"), x=0, y=0, z=6.35, rx=0, ry=0, rz=0),
    )


def top_cover_plate(
    name, w=152.4, d=254, t=12.7, slot_width=44.45, slot_end=-55.88, slope_angle=22.5
):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    return inclined_opening(plate, w / 2, slot_width, slot_end, t, slope_angle)


def inclined_opening(plate, width, length, end, thickness, angle):
    shift = thickness / math.tan(math.radians(angle))
    outline = s3d.poly(
        [
            (end - length, -thickness / 2),
            (end, -thickness / 2),
            (end - shift, thickness / 2),
            (end - length - shift, thickness / 2),
        ]
    )
    cutter = s3d.extrude("inclined_opening", outline, width, both=True)
    cutter = s3d.at(cutter, rx=90, rz=90)
    return s3d.cut(plate, cutter)
