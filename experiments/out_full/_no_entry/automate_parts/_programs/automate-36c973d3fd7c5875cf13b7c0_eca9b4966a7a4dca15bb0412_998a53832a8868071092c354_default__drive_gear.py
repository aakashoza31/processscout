import math

import sand3d as s3d


def drive_gear_alone():
    b0 = drive_gear_body()
    return s3d.assembly("drive_gear_alone", b0)


def drive_gear_body():
    return s3d.group(
        "drive_gear_body",
        s3d.transform(drive_gear("drive_gear"), x=0, y=0, z=4, rx=0, ry=0, rz=0),
    )


def drive_gear(
    name, diameter=25, thickness=8, hub_d=12.6, bore_d=2, teeth=10, rim_radius=3, clearance=0.2
):
    hub = s3d.extrude(name, s3d.circle(hub_d), thickness, both=True)
    blade = gear_blade(diameter, thickness, teeth, clearance)
    blades = s3d.at(blade, on=s3d.ring(teeth, 0))
    hub = s3d.join(hub, blades)
    envelope = rounded_envelope(diameter, thickness, rim_radius)
    hub = s3d.intersect(hub, envelope)
    return s3d.hole(hub, bore_d)


def gear_blade(diameter, thickness, teeth, clearance):
    outer = diameter
    slope = math.tan(math.radians(180 / teeth))
    outline = s3d.poly(
        [(0, -clearance), (outer, -clearance), (outer, -outer * slope + clearance), (0, clearance)]
    )
    return s3d.extrude("blade", outline, thickness, both=True)


def rounded_envelope(diameter, thickness, radius):
    r = diameter / 2
    h = thickness / 2
    outline = s3d.poly(
        [
            (0, -h),
            (r - radius, -h),
            s3d.arc(center=(r - radius, -h + radius), r=radius, start=270, end=360),
            (r, h - radius),
            s3d.arc(center=(r - radius, h - radius), r=radius, start=0, end=90),
            (0, h),
        ]
    )
    return s3d.revolve("rim", outline)
