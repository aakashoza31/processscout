import math
import sand3d as s3d


def rotary_knob():
    knob_housing = knob_housing_body()
    spindle = spinning_spindle(knob_housing, "spindle", y=29.3, z=25.52, rx=-90, ry=1.51)
    return s3d.assembly("rotary_knob", knob_housing, spindle, spindle=spindle)


def spinning_spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle = s3d.at(spindle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", spindle, frame, kind="continuous")
    return spindle


def knob_housing_body():
    bushing_piece = s3d.transform(bushing("knob_housing_bushing"), x=0, y=12.95, z=25.52, rx=0, ry=0, rz=0)
    knob_piece = s3d.transform(knob("knob_housing_knob"), x=0, y=16.3, z=18.52, rx=0, ry=0, rz=0)
    return s3d.group("knob_housing", bushing_piece, knob_piece)


def spindle_body(name):
    spindle_piece = s3d.transform(drive_shaft(f"{name}_piece"), x=0, y=0, z=-29.26, rx=90, ry=0, rz=0)
    return s3d.group(name, spindle_piece)


def bushing(name):
    ob = s3d.extrude(name, s3d.circle(12.0), 32.7, both=True)
    s3d.hole(ob, 6.0)
    return s3d.at(ob, rx=90)


def drive_shaft(name, length=58.53, diameter=6):
    shaft = s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), rx=90)
    cutter = s3d.at(
        s3d.extrude("flat_tool", s3d.rect(diameter * 2, length * 0.36), diameter),
        y=-length * 0.32,
        z=diameter * 0.5 - 0.5,
    )
    s3d.cut(shaft, cutter)
    return shaft


def knob(name, d=37, length=26, bore_d=12, small_d=2.5, depth=3.5, pitch_r=15.5):
    body = s3d.at(s3d.extrude(name, s3d.circle(d), length, both=True), rx=90)
    s3d.hole(body, bore_d, on=s3d.Frame((0, length / 2, 7), normal=(0, 1, 0)))
    front = s3d.Frame((0, -length / 2 + 1.75, 0), normal=(0, 1, 0))
    s3d.hole(body, small_d, depth=depth, on=s3d.ring(4, pitch_r, on=front))
    return body
