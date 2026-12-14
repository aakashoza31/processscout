import math

import sand3d as s3d


def fin_can_alone():
    b0 = fin_can_body()
    return s3d.assembly("fin_can_alone", b0)


def fin_can_body():
    return s3d.group(
        "fin_can_body",
        s3d.transform(fin_can("fin_can"), x=0, y=0, z=73.44, rx=0, ry=0, rz=0),
    )


def fin_can(
    name,
    body_d=44,
    bore_d=42,
    body_h=120,
    fin_r=61,
    fin_t=8,
    outer_d=163.95,
    inner_d=103.95,
    outer_z=-73.49,
    inner_z=-93.79,
    inner_x=13.18,
    body_z=13.44,
):
    tube = s3d.at(s3d.extrude(name, s3d.circle(body_d), body_h, both=True), z=body_z)
    fins = curved_fins(
        name,
        (body_d + bore_d) / 4,
        fin_r,
        fin_t,
        outer_d / 2,
        inner_d / 2,
        outer_z,
        inner_z,
        inner_x,
    )
    tube = s3d.join(tube, fins)
    return axial_bore(tube, bore_d)


def axial_bore(ob, diameter):
    return s3d.hole(ob, diameter)


def curved_fins(name, root, tip, thickness, outer_r, inner_r, outer_z, inner_z, inner_x):
    outer_x = tip - outer_r
    outer_angle = math.degrees(math.acos((root - outer_x) / outer_r))
    inner_start = math.degrees(math.acos((root - inner_x) / inner_r))
    inner_end = math.degrees(math.acos((tip - inner_x) / inner_r))
    outline = s3d.poly(
        [
            s3d.arc(center=(outer_x, outer_z), r=outer_r, start=0, end=outer_angle),
            (root, inner_z + math.sqrt(inner_r**2 - (root - inner_x) ** 2)),
            s3d.arc(center=(inner_x, inner_z), r=inner_r, start=inner_start, end=inner_end),
        ]
    )
    fin = s3d.at(s3d.extrude(name + "_fin", outline, thickness, both=True), rx=90)
    return s3d.at(fin, on=s3d.ring(4, 0))
