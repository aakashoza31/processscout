import math
import sand3d as s3d


def roller_plate():
    disc_and_rim = disc_and_rim_body()
    outer_right_roller = roller(disc_and_rim, "outer_right_roller", x=203.24, y=7.87, z=330.23, rx=-90, rz=-180)
    outer_left_roller = roller_mount(
        disc_and_rim, "outer_left_roller", x=-203.16, y=7.49, z=330.23, rx=-90, ry=-28.99, rz=-180
    )
    inner_left_roller = roller_mount(
        disc_and_rim, "inner_left_roller", x=-126.96, y=18.18, z=330.23, rx=-90, range=(-26.1, 0)
    )
    inner_right_roller = roller_mount(
        disc_and_rim, "inner_right_roller", x=127.04, y=7.98, z=330.23, rx=-90, ry=-10.46, rz=-180, range=(0, 27)
    )
    return s3d.assembly(
        "roller_plate", disc_and_rim, outer_right_roller, outer_left_roller, inner_left_roller, inner_right_roller
    )


def roller(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(roller_body(name), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def roller_mount(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0, range=(0, 26.5)):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(roller_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=range)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def disc_and_rim_body():
    mounting_disc_piece = s3d.transform(mounting_disc("mounting_disc"), x=0.04, y=12.63, z=330.23)
    outer_rim_piece = s3d.transform(outer_rim("outer_rim"), x=0.04, y=-13.57, z=330.23)
    return s3d.group("disc_and_rim", mounting_disc_piece, outer_rim_piece)


def roller_body(name):
    threaded_roller_piece = s3d.transform(threaded_roller(f"{name}_piece"), x=0, y=-0.02, z=-5.55, rx=0, ry=90, rz=180)
    return s3d.group(name, threaded_roller_piece)


def mounting_disc(name, diameter=660.4, thickness=1.59, hole_d=22, pair_pitch=48, pair_offset=102):
    disc = s3d.at(s3d.extrude(name, s3d.circle(diameter), thickness, both=True), rx=90)
    side = disc.face("+Y")
    left_frames = s3d.grid(2, 1, pair_pitch, on=side).move(x=-pair_offset)
    right_frames = s3d.grid(2, 1, pair_pitch, on=side).move(x=pair_offset)
    s3d.hole(disc, hole_d, on=left_frames)
    s3d.hole(disc, hole_d, on=right_frames)
    return disc


def threaded_roller(
    name,
    length=50.8,
    outer_d=21.34,
    bore_d=15.8,
    waist_l=11.1,
    pitch=1.814,
    end_d=16.35,
    taper_d=20.21,
    taper_angle=1.78,
    end_angle=46.78,
):
    end_l = (length - waist_l) / 2
    body = s3d.extrude(name, s3d.circle(outer_d), waist_l, both=True)
    left = s3d.at(s3d.thread("left_thread", outer_d, end_l, pitch), z=-length / 2)
    right = s3d.at(s3d.thread("right_thread", outer_d, end_l, pitch), z=waist_l / 2)
    s3d.join(body, left, right)
    bevel_l = (taper_d - end_d) / (2 * math.tan(math.radians(end_angle)))
    taper_l = (outer_d - taper_d) / (2 * math.tan(math.radians(taper_angle)))
    profile = [
        (0, -length / 2),
        (end_d / 2, -length / 2),
        (taper_d / 2, -length / 2 + bevel_l),
        (outer_d / 2, -length / 2 + bevel_l + taper_l),
        (outer_d / 2, length / 2 - bevel_l - taper_l),
        (taper_d / 2, length / 2 - bevel_l),
        (end_d / 2, length / 2),
        (0, length / 2),
    ]
    envelope = s3d.revolve("envelope", s3d.poly(profile))
    s3d.intersect(body, envelope)
    s3d.hole(body, bore_d)
    return s3d.at(body, ry=90)


def outer_rim(name):
    ob = s3d.extrude(name, s3d.circle(644.53), 50.8, both=True)
    s3d.hole(ob, 641.35)
    return s3d.at(ob, rx=90)
