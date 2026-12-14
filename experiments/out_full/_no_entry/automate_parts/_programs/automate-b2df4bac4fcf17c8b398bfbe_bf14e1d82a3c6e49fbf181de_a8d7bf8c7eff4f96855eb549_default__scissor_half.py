import math

import sand3d as s3d


def scissor_half_alone():
    b0 = scissor_half_body()
    return s3d.assembly("scissor_half_alone", b0)


def scissor_half_body():
    return s3d.group(
        "scissor_half_body",
        s3d.transform(scissor_half("scissor_half"), x=0, y=0, z=31.03, rx=0, ry=0, rz=0),
    )


def scissor_half(
    name,
    length=192.06,
    thickness=8,
    height=62.06,
    eye_d=50,
    bore_d=30,
    blade_t=3,
    neck_r=20,
    lower_r=47.81,
):
    cx = -length / 2 + eye_d / 2 + 2.06
    cz = -height / 2 + eye_d / 2 + 2.06
    neck_x = cx + 65
    neck_z = cz + 15
    upper_x = cx + 29.72
    upper_z = cz + 33.79
    lower_z = neck_z - lower_r
    tip = length / 2
    eye = make_eye(name, cx, cz, eye_d, bore_d, thickness, blade_t)
    outline = s3d.poly(
        [
            (cx + eye_d / 2 - 2, cz),
            (cx + 16.51, cz + 18.77),
            s3d.arc(center=(upper_x, upper_z), r=neck_r, start=228.65, end=331.96),
            s3d.arc(center=(neck_x, neck_z), r=neck_r, start=151.96, end=90),
            s3d.spline(
                [(neck_x, neck_z + neck_r), (tip, neck_z + neck_r / 2)],
                tangents=((1, 0), (1, -0.15)),
            ),
            (neck_x, neck_z),
            s3d.arc(center=(neck_x, lower_z), r=lower_r, start=90, end=153.2),
            (cx + eye_d / 2 - 2, cz),
        ]
    )
    blade = s3d.at(s3d.extrude("blade", outline, blade_t), rx=90)
    return s3d.join(eye, blade)


def make_eye(name, x, z, outer_d, inner_d, thickness, lip):
    r = outer_d / 2
    b = inner_d / 2
    h = thickness / 2
    profile = s3d.poly(
        [
            (b, -h + lip),
            (b, h - lip),
            s3d.arc(center=(b + lip, h - lip), r=lip, start=180, end=90),
            (r - 1, h),
            s3d.arc(center=(r - 1, h - 1), r=1, start=90, end=0),
            (r, -h + 1),
            s3d.arc(center=(r - 1, -h + 1), r=1, start=0, end=-90),
            (b + lip, -h),
            s3d.arc(center=(b + lip, -h + lip), r=lip, start=270, end=180),
        ]
    )
    return s3d.at(s3d.revolve(name, profile), x=x, z=z, rx=90)
