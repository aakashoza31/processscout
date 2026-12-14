import math

import sand3d as s3d


def slide_guide_alone():
    b0 = slide_guide_body()
    return s3d.assembly("slide_guide_alone", b0)


def slide_guide_body():
    return s3d.group(
        "slide_guide_body",
        s3d.transform(slide_guide("slide_guide"), x=0, y=0, z=37.72, rx=0, ry=0, rz=0),
    )


def slide_guide(name, length=203.2, width=96.44, height=75.44, bore=50.8, pitch=71.04):
    body = s3d.extrude(name, s3d.rect(length, width), height, both=True)
    channel = s3d.extrude(
        "channel", s3d.rect(length - 2 * bore / 2, width - 2 * bore / 2), height, both=True
    )
    body = s3d.cut(body, channel)
    s3d.hole(body, bore, depth=width, on=s3d.grid(1, 2, 0, pitch).turn(rx=90))
    return body
