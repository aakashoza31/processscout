import sand3d as s3d
import math


def rotating_mount():
    stationary_post = stationary_post_body()
    turning_plate = turntable(stationary_post, "turning_plate", x=0.05, y=0.01, z=19.09)
    return s3d.assembly("rotating_mount", stationary_post, turning_plate)


def turntable(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    turning_plate = s3d.at(turning_plate_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", turning_plate, frame, kind="continuous")
    return turning_plate


def stationary_post_body():
    support_post_piece = support_post("support_post_piece")
    support_post_piece = s3d.transform(support_post_piece, x=0.05, y=0.01, z=228.65, rx=0, ry=0, rz=0)
    return s3d.group("stationary_post", support_post_piece)


def turning_plate_body(name):
    mounting_plate_piece = mounting_plate(f"{name}_piece")
    mounting_plate_piece = s3d.transform(mounting_plate_piece, x=0, y=0, z=3.18, rx=0, ry=0, rz=0)
    return s3d.group(name, mounting_plate_piece)


def support_post(
    name,
    width=198.12,
    height=406.4,
    foot_h=25.4,
    flat_offset=60.32,
    bore_d=10.72,
    bore_depth=19.05,
    bolt_r=82.55,
):
    bottom = -height / 2
    stock = s3d.at(s3d.cylinder(name, width, height - foot_h), z=bottom + foot_h)
    flats = s3d.at(
        s3d.extrude("flats", s3d.polygon(3, 4 * flat_offset), height - foot_h),
        rz=90,
        z=bottom + foot_h,
    )
    post = s3d.intersect(stock, flats)
    foot = s3d.at(s3d.cylinder("foot", width, foot_h), z=bottom)
    post = s3d.join(post, foot)
    drill_mounts(post, bore_d, bore_depth, bolt_r, bottom)
    return post


def drill_mounts(post, diameter, depth, radius, bottom):
    face = s3d.Frame((0, 0, bottom), normal=(0, 0, -1))
    s3d.hole(post, diameter, depth=depth, on=s3d.ring(8, radius, on=face))
    s3d.hole(post, diameter, depth=depth, on=face)
    return post


def mounting_plate(
    name,
    w=400.05,
    d=400.05,
    t=44.45,
    outside_d=513.08,
    bolt_d=16.26,
    counter_d=24.13,
    counter_depth=16.51,
    outer_pitch=226.3,
    side_pitch=160.02,
    recess_d=198.12,
    recess_depth=19.05,
    bottom_d=49.96,
    bottom_depth=15.88,
    inner_pitch=82.55,
    inner_d=12.7,
):
    plate = s3d.extrude(name, s3d.rect(w, d), t, both=True)
    rim = s3d.extrude("rim", s3d.circle(outside_d), t, both=True)
    plate = s3d.intersect(plate, rim)
    mounting_bores(plate, bolt_d, counter_d, counter_depth, outer_pitch, side_pitch, t / 2)
    s3d.hole(plate, recess_d, depth=recess_depth, on=s3d.Frame((0, 0, t / 2)))
    s3d.hole(plate, inner_d, on=s3d.ring(8, inner_pitch).move(z=t / 2))
    s3d.hole(plate, bottom_d, depth=bottom_depth, on=s3d.Frame((0, 0, -t / 2), normal=(0, 0, -1)))
    return plate


def mounting_bores(plate, diameter, counter_d, depth, outer_pitch, side_pitch, top):
    s3d.hole(plate, diameter, cbore=(counter_d, depth), on=s3d.ring(4, outer_pitch, start=45).move(z=top))
    s3d.hole(plate, diameter, cbore=(counter_d, depth), on=s3d.ring(4, side_pitch).move(z=top))
