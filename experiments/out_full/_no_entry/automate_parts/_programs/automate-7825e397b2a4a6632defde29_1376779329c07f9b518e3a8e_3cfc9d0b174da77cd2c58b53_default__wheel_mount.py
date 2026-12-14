import math

import sand3d as s3d


def wheel_mount_alone():
    b0 = wheel_mount_body()
    return s3d.assembly("wheel_mount_alone", b0)


def wheel_mount_body():
    return s3d.group(
        "wheel_mount_body",
        s3d.transform(wheel_mount("wheel_mount"), x=0, y=0, z=5, rx=0, ry=0, rz=0),
    )


def wheel_mount(
    name,
    width=176.6,
    depth=120,
    thickness=10,
    center=28.3,
    opening=100,
    hub_d=30,
    spoke_width=10,
    corner_d=40,
    bore_d=10,
    counterbore_d=22.25,
    counterbore_depth=7.25,
):
    r = depth / 2
    cx = center - r * 2 / math.sqrt(3)
    cy = -corner_d
    start = 210
    end = 310
    outline = s3d.poly(
        [
            (center + r * math.cos(math.radians(120)), r * math.sin(math.radians(120))),
            (-width / 2, r / math.sqrt(3) - (width / 2 + center) / math.sqrt(3) + r / math.sqrt(3)),
            (
                cx + corner_d / 2 * math.cos(math.radians(start)),
                cy + corner_d / 2 * math.sin(math.radians(start)),
            ),
            s3d.arc(center=(cx, cy), r=corner_d / 2, start=start, end=end),
            (center + r * math.cos(math.radians(230)), r * math.sin(math.radians(230))),
            s3d.arc(center=(center, 0), r=r, start=230, end=480),
        ]
    )
    plate = s3d.extrude(name, outline, thickness, both=True)
    s3d.hole(plate, opening, on=(center, 0))
    add_spokes(plate, center, opening / 2, hub_d, spoke_width, thickness)
    s3d.hole(
        plate,
        bore_d,
        on=s3d.Frame((center, 0, thickness / 2)),
        cbore=(counterbore_d, counterbore_depth),
    )
    return plate


def add_spokes(plate, center, radius, hub_d, width, thickness):
    hub = s3d.at(s3d.extrude("hub", s3d.circle(hub_d), thickness, both=True), x=center)
    spoke = s3d.at(
        s3d.extrude("spoke", s3d.rect(radius, width), thickness, both=True), x=radius / 2
    )
    copies = s3d.at(spoke, on=s3d.ring(3, 0, on=s3d.Frame((center, 0, 0))))
    s3d.join(plate, hub, copies)
