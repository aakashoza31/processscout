import math

import sand3d as s3d


def illuminator_mount_alone():
    b0 = illuminator_mount_body()
    return s3d.assembly("illuminator_mount_alone", b0)


def illuminator_mount_body():
    return s3d.group(
        "illuminator_mount_body",
        s3d.transform(illuminator_mount("illuminator_mount"), x=0, y=0, z=25.73, rx=0, ry=0, rz=0),
    )


def illuminator_mount(
    name,
    w=44.7,
    d=40.64,
    h=51.46,
    wall=3.175,
    base=13.11,
    collar_d=36.83,
    bore_d=31.75,
    small_d=14.62,
    small_bore=8.27,
    aperture=15.875,
    rim_width=26.85,
    axis_z=3.38,
):
    cx = -wall
    cy = -1.235
    xmax = w / 2 - 2 * wall
    ymax = d / 2 - 2 * wall
    top = h / 2 - wall
    body = s3d.at(
        s3d.extrude(name, s3d.rect(w - 2 * wall, d - 2 * wall), h - wall, both=True),
        x=-wall,
        y=-wall,
        z=-wall / 2,
    )
    body = cavity(body, -w / 2 + wall, xmax - wall, -d / 2, ymax - wall, -h / 2 + base, top - wall)
    rim = s3d.at(s3d.extrude("rim", s3d.rect(rim_width, rim_width), wall), x=cx, y=cy, z=top)
    body = s3d.join(body, rim)
    large = s3d.at(
        s3d.extrude("large_collar", s3d.circle(collar_d), 2 * wall, both=True),
        x=cx,
        y=d / 2 - wall,
        z=axis_z,
        rx=90,
    )
    large = s3d.hole(
        large, bore_d, on=s3d.Frame((cx, d / 2, axis_z), (0, 1, 0)), csk=(bore_d + wall * 0.4, 90)
    )
    body = s3d.join(body, large)
    small = s3d.at(
        s3d.extrude("small_collar", s3d.circle(small_d), 2 * wall), x=xmax, y=cy, z=axis_z, ry=90
    )
    small = s3d.chamfer(small, wall * 0.8, edges="top")
    body = s3d.join(body, small)
    body = s3d.hole(body, small_bore, on=s3d.Frame((w / 2, cy, axis_z), (1, 0, 0)), depth=3 * wall)
    body = s3d.pocket(
        body,
        s3d.rect(4 * wall, wall * 0.8),
        on=s3d.Frame((cx, ymax, axis_z - wall * 0.04), (0, 1, 0)),
        depth=2 * wall,
    )
    body = top_opening(body, aperture, rim_width - wall, cx, cy, h / 2, wall)
    return body


def cavity(ob, x0, x1, y0, y1, z0, z1):
    tool = s3d.at(
        s3d.extrude("cavity", s3d.rect(x1 - x0, y1 - y0), z1 - z0),
        x=(x0 + x1) / 2,
        y=(y0 + y1) / 2,
        z=z0,
    )
    return s3d.cut(ob, tool)


def top_opening(ob, opening, rim_opening, x, y, z, t):
    ob = s3d.pocket(ob, s3d.rect(rim_opening, rim_opening), depth=t, on=s3d.Frame((x, y, z)))
    ob = s3d.pocket(ob, s3d.rect(opening, opening), depth=2 * t, on=s3d.Frame((x, y, z)))
    bevel = t * 0.4
    tool = s3d.at(
        s3d.extrude(
            "aperture_bevel", s3d.rect(opening + 2 * bevel, opening + 2 * bevel), bevel, taper=45
        ),
        x=x,
        y=y,
        z=z - t,
        rx=180,
    )
    return s3d.cut(ob, tool)
