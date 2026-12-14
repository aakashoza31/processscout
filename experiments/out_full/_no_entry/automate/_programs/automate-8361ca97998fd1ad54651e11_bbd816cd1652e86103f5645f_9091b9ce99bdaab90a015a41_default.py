import sand3d as s3d
import math


def guide_plate_with_sliding_pin():
    fixed_plate = fixed_plate_body()
    moving_pin = pin(fixed_plate, "moving_pin", z=20)
    return s3d.assembly("guide_plate_with_sliding_pin", fixed_plate, moving_pin)


def pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_pin = s3d.at(moving_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_pin, frame, kind="prismatic", range=(-17.7, 0))
    return moving_pin


def fixed_plate_body():
    guide_plate_piece = s3d.transform(guide_plate("guide_plate_piece"), x=0, y=0, z=10, rx=0, ry=0, rz=0)
    return s3d.group("fixed_plate", guide_plate_piece)


def moving_pin_body(name):
    moving_pin_piece = s3d.transform(sliding_pin(f"{name}_piece"), x=0, y=0, z=10.2, rx=0, ry=0, rz=0)
    return s3d.group(name, moving_pin_piece)


def guide_plate(name, w=150, d=100, t=20, bore_d=4.2, center_d=20, hole_r=70.75, shaft_d=10, shaft_r=83.22):
    plate = s3d.extrude(name, s3d.rect(w, d, r=5), t, both=True)
    s3d.hole(plate, bore_d, depth=t, on=s3d.ring(4, hole_r, start=45, angle=170))
    s3d.hole(plate, shaft_d, depth=t, on=s3d.ring(4, shaft_r, start=45, angle=100))
    s3d.hole(plate, center_d, depth=16)
    s3d.chamfer(plate, 2, edges="top")
    return plate


def sliding_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(20.0), 25.0, both=True))
