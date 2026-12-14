import math

import sand3d as s3d


def fan_housing_alone():
    b0 = fan_housing_body()
    return s3d.assembly("fan_housing_alone", b0)


def fan_housing_body():
    return s3d.group(
        "fan_housing_body",
        s3d.transform(fan_housing("fan_housing"), x=0, y=0, z=10, rx=0, ry=0, rz=0),
    )


def fan_housing(
    name,
    w=55.1,
    d=56.88,
    h=20,
    wall=2,
    corner=6.09,
    aperture=31,
    post_d=7,
    screw_d=3,
    vent_pitch=5,
    vent_w=2,
):
    body = s3d.extrude(name, s3d.rect(w, d, r=corner), h, both=True)
    s3d.chamfer(body, wall, edges="top")
    inside = s3d.at(
        s3d.extrude("inside", s3d.rect(w - 2 * wall, d - 2 * wall, r=corner - wall), h, both=True),
        z=-wall,
    )
    s3d.cut(body, inside)
    s3d.pocket(body, s3d.rect(aperture, aperture), on=body.face("top"))
    add_posts(body, w, d, h, wall, post_d, screw_d)
    add_lobes(body, aperture, h, wall, post_d, screw_d)
    add_vents(body, w, h, wall, vent_pitch, vent_w)
    add_windows(body, d, h, wall)
    s3d.hole(body, 5.5, on=s3d.Frame((0, -21.06, h / 2)), csk=(6, 90))
    return body


def add_posts(body, w, d, h, wall, post_d, screw_d):
    frames = s3d.grid(2, 2, 40.24, 42.12)
    post = s3d.at(s3d.cylinder("post", post_d, 16.65), z=h / 2 - wall - 16.65)
    s3d.join(body, s3d.at(post, on=frames))
    s3d.hole(body, screw_d, on=s3d.grid(2, 2, 40.24, 42.12, on=s3d.Frame((0, 0, h / 2))))


def add_lobes(body, aperture, h, wall, post_d, screw_d):
    pitch = aperture - post_d
    lobes = s3d.at(s3d.cylinder("aperture_lobe", post_d + wall, wall), z=h / 2 - wall)
    s3d.join(body, s3d.at(lobes, on=s3d.grid(2, 2, pitch, pitch)))
    s3d.hole(body, screw_d, on=s3d.grid(2, 2, pitch, pitch, on=s3d.Frame((0, 0, h / 2))))


def add_vents(body, w, h, wall, pitch, width):
    tool = s3d.extrude("vent", s3d.rect(width, h - 2 * wall, r=width / 2), w + wall, both=True)
    tool = s3d.at(tool, rx=90, ry=90)
    s3d.cut(body, s3d.at(tool, on=s3d.grid(1, 7, 0, pitch)))


def add_windows(body, d, h, wall):
    tool = s3d.extrude("connector", s3d.rect(9, 7), wall * 2, both=True)
    tool = s3d.at(tool, rx=90, x=-13.12, y=-d / 2, z=-4.65)
    s3d.cut(body, tool)
    large = s3d.extrude("large_connector", s3d.rect(16, 16), wall * 2, both=True)
    s3d.cut(body, s3d.at(large, rx=90, x=5, y=d / 2, z=-0.15))
