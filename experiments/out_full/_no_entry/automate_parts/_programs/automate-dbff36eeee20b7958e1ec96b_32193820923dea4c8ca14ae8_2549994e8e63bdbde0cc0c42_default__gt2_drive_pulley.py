import math

import sand3d as s3d


def gt2_drive_pulley_alone():
    b0 = gt2_drive_pulley_body()
    return s3d.assembly("gt2_drive_pulley_alone", b0)


def gt2_drive_pulley_body():
    return s3d.group(
        "gt2_drive_pulley_body",
        s3d.transform(gt2_drive_pulley("gt2_drive_pulley"), x=0, y=0, z=7.5, rx=0, ry=0, rz=0),
    )


def gt2_drive_pulley(
    name, length=14, diameter=15, bore_d=5, hub_d=12.2, hub_length=7, radial_d=2.5, rim_length=1
):
    collar_length = length - hub_length - rim_length
    collar = s3d.at(
        s3d.extrude(name, s3d.circle(diameter), collar_length, both=True),
        x=(collar_length - length) / 2,
        ry=90,
    )
    hub = s3d.at(
        s3d.extrude("hub", s3d.circle(hub_d), hub_length, both=True),
        x=length / 2 - rim_length - hub_length / 2,
        ry=90,
    )
    rim = s3d.at(
        s3d.extrude("rim", s3d.circle(diameter), rim_length, both=True),
        x=(length - rim_length) / 2,
        ry=90,
    )
    pulley = s3d.join(collar, hub, rim)
    drill_bores(pulley, length, diameter, bore_d, radial_d, (collar_length - length) / 2)
    return pulley


def drill_bores(pulley, length, diameter, bore_d, radial_d, collar_x):
    s3d.hole(pulley, bore_d, on=s3d.Frame((length / 2, 0, 0), normal=(1, 0, 0)))
    s3d.hole(
        pulley,
        radial_d,
        on=s3d.Frame((collar_x, 0, diameter / 2), normal=(0, 0, 1)),
        depth=(diameter - bore_d) / 2 + radial_d / 2,
    )
    s3d.hole(
        pulley,
        radial_d,
        on=s3d.Frame((collar_x, diameter / 2, 0), normal=(0, 1, 0)),
        depth=(diameter - bore_d) / 2 + radial_d / 2,
    )
