import math

import sand3d as s3d


def lock_cam_alone():
    b0 = lock_cam_body()
    return s3d.assembly("lock_cam_alone", b0)


def lock_cam_body():
    return s3d.group(
        "lock_cam_body",
        s3d.transform(lock_cam("lock_cam"), x=0, y=0, z=1.27, rx=0, ry=0, rz=0),
    )


def lock_cam(name, t=2.54, shaft_d=10.16, relief_d=12.7, bore_d=7.62, pitch_r=6.68, relief_r=11.76):
    cx, cy = 0.05, -2.09
    offset = t / 2
    rise = math.sqrt(pitch_r**2 - offset**2)
    plate = s3d.extrude(name, s3d.circle(2 * bore_d), t, both=True)
    lobe = s3d.at(s3d.extrude("lobe", s3d.circle(shaft_d), t, both=True), x=offset, y=rise)
    mate = s3d.transform(s3d.copy(lobe), mirror="x")
    s3d.intersect(lobe, mate)
    s3d.join(plate, s3d.at(lobe, on=s3d.ring(3, 0)))
    s3d.transform(plate, x=cx, y=cy)
    reliefs(plate, relief_d, relief_r, s3d.Frame((0.09, -2.07, t / 2)))
    s3d.hole(plate, bore_d, on=s3d.Frame((cx, cy, t / 2)))
    return plate


def reliefs(ob, diameter, radius, frame):
    return s3d.hole(ob, diameter, on=s3d.ring(3, radius, start=30, on=frame))
