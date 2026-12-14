import math

import sand3d as s3d


def perforated_table_alone():
    b0 = perforated_table_body()
    return s3d.assembly("perforated_table_alone", b0)


def perforated_table_body():
    return s3d.group(
        "perforated_table_body",
        s3d.transform(perforated_table("perforated_table"), x=0, y=0, z=12.7, rx=0, ry=0, rz=0),
    )


def perforated_table(name, width=609.6, thickness=25.4):
    plate = s3d.extrude(name, s3d.rect(width, width), thickness, both=True)
    drill_pattern(plate, width)
    return plate


def drill_pattern(plate, width):
    # Five holes on an outer ring, eight on a middle ring, and twelve on an inner ring.
    outer = s3d.ring(5, width * 0.239, start=90)
    middle = s3d.ring(8, width * 0.168, start=22.5)
    inner = s3d.ring(12, width * 0.084)
    s3d.hole(plate, 8, on=outer)
    s3d.hole(plate, 8, on=middle)
    s3d.hole(plate, 8, on=inner)
