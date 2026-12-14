import math
import sand3d as s3d


def perforated_plate_rack():
    part_a = part_a_body()
    adjustable_rod = rod(part_a, "adjustable_rod", x=-58.73, y=-64.31, z=75.95, rx=90, rz=90)
    return s3d.assembly("perforated_plate_rack", part_a, adjustable_rod)


def rod(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    frame_2 = frame.turn(ry=-90)
    adjustable_rod = s3d.at(adjustable_rod_body(f"{name}"), on=frame_2)
    s3d.joint(f"{name}_slide", adjustable_rod, frame, kind="prismatic", range=(-9.5, 127))
    s3d.joint(f"{name}_spin", adjustable_rod, frame_2, kind="continuous")
    return adjustable_rod


def part_a_body():
    perforated_plate_1 = s3d.transform(perforated_plate("perforated_plate_1"), x=0.01, y=-26.21, z=76.21)
    perforated_plate_2 = s3d.transform(perforated_plate("perforated_plate_2"), x=0.01, y=57.93, z=76.21)
    perforated_plate_3 = s3d.transform(perforated_plate("perforated_plate_3"), x=0.01, y=-57.96, z=76.21)
    support_rod_1 = s3d.transform(support_rod("support_rod_1"), x=0.01, y=-0.01, z=76.21)
    support_rod_2 = s3d.transform(support_rod("support_rod_2"), x=0.1, y=-0.01, z=14.3)
    support_rod_4 = s3d.transform(support_rod("support_rod_4"), x=0.01, y=-0.01, z=138.12)
    support_rod_5 = s3d.transform(support_rod("support_rod_5"), x=58.74, y=-0.01, z=76.01)
    return s3d.group(
        "part_a_body",
        perforated_plate_1,
        perforated_plate_2,
        perforated_plate_3,
        support_rod_1,
        support_rod_2,
        support_rod_4,
        support_rod_5,
    )


def adjustable_rod_body(name):
    piece = s3d.transform(support_rod(f"{name}_piece"), x=0, y=0, z=-64.29, rx=90)
    return s3d.group(name, piece)


def perforated_plate(
    name, w=146.05, t=12.7, h=152.4, large_d=60.32, radius=47.15, small_d=9.53, pitch=61.91, side_pitch=117.48
):
    plate = s3d.extrude(name, s3d.rect(w, h), t, both=True)
    plate = large_bores(plate, large_d, radius)
    plate = mounting_bores(plate, small_d, pitch, side_pitch)
    return s3d.at(plate, rx=90)


def large_bores(plate, diameter, radius):
    return s3d.hole(plate, diameter, on=s3d.ring(4, radius, start=45))


def mounting_bores(plate, diameter, pitch, side_pitch):
    plate = s3d.hole(plate, diameter, on=s3d.grid(1, 3, 0, pitch))
    return s3d.hole(plate, diameter, on=s3d.grid(2, 1, side_pitch))


def support_rod(name):
    return s3d.at(s3d.extrude(name, s3d.circle(9.53), 128.59, both=True), rx=90)
