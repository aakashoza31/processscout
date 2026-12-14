import math

import sand3d as s3d


def seed_tray_alone():
    b0 = seed_tray_body()
    return s3d.assembly("seed_tray_alone", b0)


def seed_tray_body():
    return s3d.group(
        "seed_tray_body",
        s3d.transform(seed_tray("seed_tray"), x=0, y=0, z=6.43, rx=0, ry=0, rz=0),
    )


def seed_tray(name, d=70, t=12.5, bore_d=10, bore_depth=5, pitch=13):
    tray = s3d.extrude(name, s3d.circle(d), t, both=True)
    seed_wells(tray, bore_d, bore_depth, pitch)
    return tray


def seed_wells(tray, diameter, depth, pitch):
    frames = s3d.grid(4, 4, pitch, pitch, on=tray.face("top"))
    s3d.hole(tray, diameter, depth=depth, on=frames)
    tips = s3d.grid(4, 4, pitch, pitch, on=tray.face("top").offset(-depth))
    return s3d.hole(tray, 0, depth=diameter / 2, csk=(diameter, 90), on=tips)
