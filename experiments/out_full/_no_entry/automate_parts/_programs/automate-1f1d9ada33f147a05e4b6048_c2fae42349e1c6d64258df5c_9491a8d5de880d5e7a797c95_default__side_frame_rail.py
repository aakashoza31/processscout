import math

import sand3d as s3d


def side_frame_rail_alone():
    b0 = side_frame_rail_body()
    return s3d.assembly("side_frame_rail_alone", b0)


def side_frame_rail_body():
    return s3d.group(
        "side_frame_rail_body",
        s3d.transform(side_frame_rail("side_frame_rail"), x=0, y=0, z=40.88, rx=0, ry=0, rz=0),
    )


def side_frame_rail(
    name,
    length=278.11,
    thick=4.76,
    height=81.75,
    eye_d=31.75,
    bore_d=18.54,
    rail_w=12.7,
    slot_d=6.35,
    pitch=15.87,
    rail_z=25,
    left_x=-123.18,
    leg_x=107.3,
    window_w=42.86,
    window_pitch=84.9,
):
    end_x = length / 2 - rail_w / 2
    rail = s3d.at(
        s3d.extrude(name, s3d.rect(end_x - left_x, rail_w), thick, both=True),
        x=(end_x + left_x) / 2,
        y=rail_z,
    )
    cap = s3d.at(s3d.extrude("cap", s3d.circle(rail_w), thick, both=True), x=end_x, y=rail_z)
    eye = s3d.at(s3d.extrude("eye", s3d.circle(eye_d), thick, both=True), x=left_x, y=rail_z)
    leg = s3d.at(s3d.extrude("leg", s3d.rect(rail_w, 2 * rail_z), thick, both=True), x=leg_x)
    lower = s3d.at(
        s3d.extrude("lower_eye", s3d.circle(eye_d), thick, both=True),
        x=leg_x,
        y=-height / 2 + eye_d / 2,
    )
    rail = s3d.join(rail, cap, eye, leg, lower)
    rail = eye_bores(rail, bore_d, left_x, leg_x, rail_z)
    rail = rail_openings(
        rail, slot_d, pitch, rail_z, left_x, leg_x, thick, end_x, window_w, window_pitch
    )
    return s3d.transform(rail, rx=90)


def eye_bores(ob, d, left_x, leg_x, z):
    s3d.hole(ob, d, on=(left_x, z))
    return s3d.hole(ob, d, on=(leg_x, -z))


def rail_openings(ob, d, pitch, z, left_x, leg_x, t, end_x, window_w, window_pitch):
    s3d.hole(ob, d, on=(left_x + 17.78, z))
    frames = s3d.grid(2, 1, 2 * pitch).move(x=left_x + 57.455, y=z, z=t / 2)
    s3d.pocket(ob, s3d.slot(pitch + d, d), on=frames)
    frames = s3d.grid(2, 1, window_pitch).move(x=36.89, y=z, z=t / 2)
    s3d.pocket(ob, s3d.rect(window_w, t), on=frames)
    s3d.pocket(ob, s3d.rect(d, t), on=s3d.Frame((end_x, z, t / 2)))
    return s3d.pocket(ob, s3d.slot(15.08 + d, d), on=s3d.Frame((leg_x, 7.94, t / 2)).turn(rz=90))
