import math

import sand3d as s3d


def vented_cover_alone():
    b0 = vented_cover_body()
    return s3d.assembly("vented_cover_alone", b0)


def vented_cover_body():
    return s3d.group(
        "vented_cover_body",
        s3d.transform(vented_cover("vented_cover"), x=0, y=0, z=10.5, rx=0, ry=0, rz=0),
    )


def vented_cover(
    name, w=150.24, d=90.77, h=21, wall=3, roof_t=2, corner=7, hole_d=2.5, pitch=10, row_pitch=14
):
    roof = s3d.at(s3d.extrude(name, s3d.rect(w, d, r=corner), 2 * roof_t), z=h / 2 - 2 * roof_t)
    s3d.fillet(roof, roof_t, edges="top")
    recess = s3d.at(
        s3d.extrude("underside", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), roof_t),
        z=h / 2 - 2 * roof_t,
    )
    s3d.cut(roof, recess)
    s3d.hole(roof, hole_d, on=s3d.grid(10, 3, pitch, row_pitch, on=s3d.Frame((0, -wall, h / 2))))
    rear = rear_wall(w, d, h, wall, roof_t, corner)
    s3d.join(roof, rear)
    return roof


def rear_wall(w, d, h, wall, roof_t, corner):
    rim = s3d.at(s3d.extrude("rear", s3d.rect(w, d, r=corner), h - 2 * roof_t), z=-h / 2)
    cavity = s3d.at(
        s3d.extrude("rear_inside", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), h),
        z=-h / 2,
    )
    s3d.cut(rim, cavity)
    trim = s3d.at(s3d.box("trim", w + 2 * wall, 2 * d, 2 * h), y=-d / 2 - corner, z=-h)
    s3d.cut(rim, trim)
    return rim
