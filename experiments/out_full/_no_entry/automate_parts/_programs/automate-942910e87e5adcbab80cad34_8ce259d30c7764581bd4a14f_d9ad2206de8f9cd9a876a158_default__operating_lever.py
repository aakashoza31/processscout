import math

import sand3d as s3d


def operating_lever_alone():
    b0 = operating_lever_body()
    return s3d.assembly("operating_lever_alone", b0)


def operating_lever_body():
    return s3d.group(
        "operating_lever_body",
        s3d.transform(operating_lever("operating_lever"), x=0, y=0, z=60, rx=0, ry=0, rz=0),
    )


def operating_lever(name, length=1010.18, span=474.56, height=120, tang_thickness=18.4):
    scale = length / 424

    def point(x, y):
        return ((x - 225) * scale, (224.5 - y) * span / 199)

    outline = s3d.poly(
        [
            point(46, 148),
            point(432, 324),
            point(437, 313),
            point(97, 159),
            point(105, 141),
            point(77, 152),
            point(49, 141),
        ]
    )
    lever = s3d.extrude(name, outline, height, both=True)
    tang = s3d.extrude(
        "tang",
        s3d.poly([point(13, 128), point(47, 144), point(50, 141), point(15, 125)]),
        tang_thickness,
        both=True,
    )
    return s3d.join(lever, tang)
