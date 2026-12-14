import math

import sand3d as s3d


def horizontal_drive_housing_alone():
    b0 = horizontal_drive_housing_body()
    return s3d.assembly("horizontal_drive_housing_alone", b0)


def horizontal_drive_housing_body():
    return s3d.group(
        "horizontal_drive_housing_body",
        s3d.transform(
            horizontal_drive_housing("horizontal_drive_housing"),
            x=0,
            y=0,
            z=25.04,
            rx=0,
            ry=0,
            rz=0,
        ),
    )


def horizontal_drive_housing(
    name, width=50, length=80.5, height=50.07, wall=2.5, rear_radius=5, opening_d=23, draft=1
):
    h = height - 0.07
    outline = s3d.poly(
        [
            (-width / 2, length / 2),
            (-width / 2, -length / 2 + rear_radius),
            s3d.arc(
                center=(-width / 2 + rear_radius, -length / 2 + rear_radius),
                r=rear_radius,
                start=180,
                end=270,
            ),
            (width / 2 - rear_radius, -length / 2),
            s3d.arc(
                center=(width / 2 - rear_radius, -length / 2 + rear_radius),
                r=rear_radius,
                start=270,
                end=360,
            ),
            (width / 2, length / 2),
        ]
    )
    housing = s3d.at(s3d.extrude(name, outline, h), z=-h / 2)
    housing = hollow_housing(housing, width, length, h, wall, draft)
    housing = drive_opening(housing, length, h, opening_d, wall, rear_radius)
    front = s3d.Frame((0, length / 2, -8.75), normal=(0, 1, 0))
    s3d.hole(housing, wall * 2, on=s3d.grid(2, 2, 39.22, 22.5, on=front), depth=wall * 4)
    return housing


def hollow_housing(ob, width, length, height, wall, draft):
    cavity = s3d.extrude(
        "cavity",
        s3d.rect(width - 2 * wall - 1.66, length - 2 * wall - 1.66, r=wall),
        height,
        taper=-draft,
    )
    s3d.fillet(cavity, wall, edges="bottom")
    cavity = s3d.at(cavity, z=-height / 2 + wall)
    return s3d.cut(ob, cavity)


def drive_opening(ob, length, height, diameter, wall, radius):
    r = diameter / 2
    profile = s3d.poly(
        [
            (-r - radius, height / 2),
            s3d.arc(center=(-r - radius, height / 2 - radius), r=radius, start=90, end=0),
            (-r, 0),
            s3d.arc(center=(0, 0), r=r, start=180, end=360),
            (r, height / 2 - radius),
            s3d.arc(center=(r + radius, height / 2 - radius), r=radius, start=180, end=90),
            (r + radius, height),
            (-r - radius, height),
        ]
    )
    tool = s3d.at(s3d.extrude("opening", profile, wall * 4, both=True), rx=90, y=length / 2 - wall)
    return s3d.cut(ob, tool)
