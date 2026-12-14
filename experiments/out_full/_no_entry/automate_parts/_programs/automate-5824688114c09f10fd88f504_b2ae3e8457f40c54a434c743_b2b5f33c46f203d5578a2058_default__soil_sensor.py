import math

import sand3d as s3d


def soil_sensor_alone():
    b0 = soil_sensor_body()
    return s3d.assembly("soil_sensor_alone", b0)


def soil_sensor_body():
    return s3d.group(
        "soil_sensor_body",
        s3d.transform(soil_sensor("soil_sensor"), x=0, y=0, z=11.69, rx=0, ry=0, rz=0),
    )


def soil_sensor(
    name,
    diameter=70,
    plate_h=15,
    top_z=11.5,
    bevel=1.5,
    ear_d=8,
    ear_pitch=17.8,
    ear_length=6,
    ear_z=-7.5,
    ear_y=6,
    outer_pitch=27.5,
    outer_hole=3.5,
    inner_pitch=12.5,
    inner_hole=5.5,
    well_pitch=17.5,
    well_d=5,
    mouth_d=8.5,
):
    bottom = top_z - plate_h
    body = s3d.at(s3d.extrude(name, s3d.circle(diameter), plate_h), z=bottom)
    body = s3d.chamfer(body, bevel, edges="top", angle=30.96)
    body = drill_patterns(
        body,
        top_z,
        plate_h,
        outer_pitch,
        outer_hole,
        inner_pitch,
        inner_hole,
        well_pitch,
        well_d,
        mouth_d,
    )
    body = mounting_ears(body, bottom, ear_d, ear_pitch, ear_length, ear_z, ear_y)
    return body


def drill_patterns(body, top, depth, outer_r, outer_d, inner_r, inner_d, well_r, well_d, mouth_d):
    s3d.hole(body, outer_d, on=s3d.ring(12, outer_r, start=15).move(z=top), depth=depth)
    s3d.hole(body, inner_d, on=s3d.ring(3, inner_r, start=90).move(z=top), depth=depth)
    s3d.hole(
        body,
        well_d,
        on=s3d.ring(3, well_r, start=270).move(z=top),
        depth=10,
        csk=(mouth_d, 21.8 * 2),
    )
    return body


def mounting_ears(body, bottom, diameter, pitch, length, z, y):
    ear = s3d.extrude("ear", s3d.circle(diameter), length, both=True)
    ear = s3d.at(ear, rx=90, x=pitch / 2, y=y, z=z)
    neck = s3d.at(
        s3d.extrude("neck", s3d.rect(diameter, length), bottom - z), x=pitch / 2, y=y, z=z
    )
    ear = s3d.join(ear, neck)
    s3d.hole(
        ear, diameter * 0.4, on=s3d.Frame((pitch / 2, y + length / 2, z), (0, 1, 0)), depth=length
    )
    twin = s3d.transform(s3d.copy(ear), mirror="x")
    return s3d.join(body, ear, twin)
