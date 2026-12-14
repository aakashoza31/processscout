import math

import sand3d as s3d


def caster_fork_alone():
    b0 = caster_fork_body()
    return s3d.assembly("caster_fork_alone", b0)


def caster_fork_body():
    return s3d.group(
        "caster_fork_body",
        s3d.transform(caster_fork("caster_fork"), x=0, y=0, z=28.57, rx=0, ry=0, rz=0),
    )


def caster_fork(
    name, width=38.1, depth=31.75, height=57.15, bore_d=6.35, ear_pitch=28.57, ear_t=3.175
):
    radius = width / 2
    axle_z = -height / 2 + radius
    top_z = height / 2
    crown_t = height / 2 - 25.4
    crown = s3d.at(
        s3d.extrude("crown", s3d.rect(width, depth), crown_t, both=True), z=top_z - crown_t / 2
    )
    upper_h = 25.4 - axle_z
    ear = s3d.extrude("ear", s3d.rect(width, ear_t), upper_h, both=True)
    ear = s3d.at(ear, z=axle_z + upper_h / 2, y=-(depth - ear_t) / 2)
    lower = s3d.extrude("lower", s3d.circle(width), ear_t, both=True)
    lower = s3d.at(lower, rx=90, z=axle_z, y=-(depth - ear_t) / 2)
    ear = s3d.join(ear, lower)
    other = s3d.transform(s3d.copy(ear), mirror="y")
    part = s3d.join(crown, ear, other)
    s3d.hole(part, bore_d, depth=ear_t, on=s3d.grid(1, 2, 0, ear_pitch).move(z=axle_z))
    return part
