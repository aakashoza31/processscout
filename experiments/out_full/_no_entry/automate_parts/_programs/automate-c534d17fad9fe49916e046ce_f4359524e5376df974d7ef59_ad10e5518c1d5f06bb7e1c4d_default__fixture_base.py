import math

import sand3d as s3d


def fixture_base_alone():
    b0 = fixture_base_body()
    return s3d.assembly("fixture_base_alone", b0)


def fixture_base_body():
    return s3d.group(
        "fixture_base_body",
        s3d.transform(fixture_base("fixture_base"), x=0, y=0, z=326.35, rx=0, ry=0, rz=0),
    )


def fixture_base(
    name,
    w=1151.7,
    d=914.4,
    h=652.69,
    wall=125.92,
    valley_end=-246.73,
    step_end=-230.85,
    shoulder=-149.1,
    lip=-107.82,
    tongue_end=438.15,
    floor=145.14,
    step=19.05,
    rise=47.62,
    ledge=66.68,
    cap=6.35,
):
    bottom = -h / 2
    z1 = bottom + floor
    z2 = z1 + step
    z3 = z2 + rise
    z4 = z3 + ledge
    z5 = z4 + cap
    outline = s3d.poly(
        [
            (-w / 2, bottom),
            (w / 2, bottom),
            (w / 2, z5),
            (lip, z5),
            (lip, z4),
            (shoulder, z4),
            (shoulder, z3),
            (step_end, z3),
            (step_end, z2),
            (valley_end, z2),
            (valley_end, z1),
            (-w / 2 + wall, z1),
            (-w / 2 + wall, h / 2),
            (-w / 2, h / 2),
        ]
    )
    base = s3d.extrude(name, outline, d * 2 / 3, both=True)
    base = s3d.at(base, rx=90, y=d / 6)
    tongue = s3d.extrude("tongue", s3d.rect(tongue_end - shoulder, d / 3), z5 - bottom, both=True)
    tongue = s3d.at(tongue, x=(tongue_end + shoulder) / 2, y=-d / 3, z=(bottom + z5) / 2)
    return s3d.join(base, tongue)
