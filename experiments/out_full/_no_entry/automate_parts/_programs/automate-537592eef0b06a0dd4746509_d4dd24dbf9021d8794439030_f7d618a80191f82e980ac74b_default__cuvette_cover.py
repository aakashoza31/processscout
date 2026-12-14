import math

import sand3d as s3d


def cuvette_cover_alone():
    b0 = cuvette_cover_body()
    return s3d.assembly("cuvette_cover_alone", b0)


def cuvette_cover_body():
    return s3d.group(
        "cuvette_cover_body",
        s3d.transform(cuvette_cover("cuvette_cover"), x=0, y=0, z=14.93, rx=0, ry=0, rz=0),
    )


def cuvette_cover(name, width=23.42, height=29.85, inner=15.8, roof_z=11.75):
    cavity_height = height / 2 + roof_z
    cavity_offset = (roof_z - height / 2) / 2
    body = s3d.extrude(name, s3d.rect(width, width), height, both=True)
    void = s3d.extrude("cavity", s3d.rect(inner, inner), cavity_height, both=True)
    void = s3d.at(void, z=cavity_offset)
    s3d.cut(body, void)
    return body
