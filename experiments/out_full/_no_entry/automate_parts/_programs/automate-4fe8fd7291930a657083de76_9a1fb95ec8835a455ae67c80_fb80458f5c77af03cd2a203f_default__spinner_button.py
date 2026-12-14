import math

import sand3d as s3d


def spinner_button_alone():
    b0 = spinner_button_body()
    return s3d.assembly("spinner_button_alone", b0)


def spinner_button_body():
    return s3d.group(
        "spinner_button_body",
        s3d.transform(spinner_button("spinner_button"), x=0, y=0, z=3.79, rx=0, ry=0, rz=0),
    )


def spinner_button(
    name,
    stem_d=8.15,
    stem_len=3.59,
    collar_d=10.25,
    collar_len=1,
    rim_d=16.05,
    rim_r=1.5,
    sphere_d=41.75,
    sphere_z=23.18,
    underside=0.8,
):
    shoulder = underside - collar_len
    stem = s3d.at(s3d.cylinder(name, stem_d, stem_len), z=shoulder - stem_len)
    collar = s3d.at(s3d.cylinder("collar", collar_d, collar_len), z=shoulder)
    head = dish_head("head", rim_d / 2, rim_r, sphere_d / 2, sphere_z, underside)
    return s3d.join(stem, collar, head)


def dish_head(name, radius, rounding, sphere_r, sphere_z, base):
    cz = base + rounding
    tangent = math.degrees(math.atan2(sphere_z - cz, -radius))
    outline = s3d.poly(
        [
            (0, base),
            (radius, base),
            s3d.arc(center=(radius, cz), r=rounding, start=-90, end=tangent),
            s3d.arc(center=(0, sphere_z), r=sphere_r, start=tangent - 180, end=-90),
            (0, base),
        ]
    )
    return s3d.revolve(name, outline)
