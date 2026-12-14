import math

import sand3d as s3d


def housing_cover_alone():
    b0 = housing_cover_body()
    return s3d.assembly("housing_cover_alone", b0)


def housing_cover_body():
    return s3d.group(
        "housing_cover_body",
        s3d.transform(housing_cover("housing_cover"), x=0, y=0, z=2.5, rx=0, ry=0, rz=0),
    )


def housing_cover(name, w=42.66, d=32.25, t=5):
    skin = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=2), t - 3, both=True), z=1.5)
    rail = s3d.at(s3d.extrude("rail", s3d.rect(w - 4, 2), 3, both=True), y=-13.12, z=-1)
    cover = s3d.join(skin, rail)
    s3d.hole(cover, 2, on=[(-18.33, 13.12), (18.33, 13.12), (18.33, -2.15), (-18.33, -5.27)])
    s3d.hole(cover, 4.36, depth=2, on=(6.37, 2.73))
    s3d.hole(cover, 5.4, depth=2, on=(-8.33, 2.73))
    return cover
