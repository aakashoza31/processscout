import math

import sand3d as s3d


def angled_top_rail_alone():
    b0 = angled_top_rail_body()
    return s3d.assembly("angled_top_rail_alone", b0)


def angled_top_rail_body():
    return s3d.group(
        "angled_top_rail_body",
        s3d.transform(angled_top_rail("angled_top_rail"), x=0, y=0, z=15.88, rx=0, ry=0, rz=0),
    )


def angled_top_rail(name, length=577.85, width=12.7, height=31.75):
    section = s3d.poly(
        [
            (-height / 2, -width / 2),
            (-height / 2, width / 2),
            (height / 2, width / 2),
            (height / 2 - width, -width / 2),
        ]
    )
    rail = s3d.extrude(name, section, length, both=True)
    return s3d.at(rail, ry=90)
