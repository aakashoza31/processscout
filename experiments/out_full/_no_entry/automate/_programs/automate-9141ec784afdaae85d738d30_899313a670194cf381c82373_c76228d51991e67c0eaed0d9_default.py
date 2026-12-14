import sand3d as s3d
import math


def rotary_sieve():
    part_a = part_a_body()
    sliding_filter = filter(part_a, "sliding_filter", x=0.02, y=-47.14, z=-0.01)
    return s3d.assembly("rotary_sieve", part_a, sliding_filter)


def filter(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_filter = s3d.at(sliding_filter_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_filter, frame, kind="prismatic", range=(0, 5))
    s3d.joint(f"{name}_spin", sliding_filter, frame, kind="continuous")
    return sliding_filter


def part_a_body():
    twin_aperture_plate_piece = twin_aperture_plate("twin_aperture_plate_piece")
    twin_aperture_plate_piece = s3d.transform(twin_aperture_plate_piece, x=0.02, y=-0.04, z=4.99)
    retaining_ring_piece_1 = retaining_ring("part_a_body_retaining_ring_1")
    retaining_ring_piece_1 = s3d.transform(retaining_ring_piece_1, x=0.02, y=-47.14, z=8.49)
    perforated_filter_piece_1 = perforated_filter("part_a_body_perforated_filter_1")
    perforated_filter_piece_1 = s3d.transform(perforated_filter_piece_1, x=0.02, y=46.78, z=2.49)
    retaining_ring_piece_2 = retaining_ring("part_a_body_retaining_ring_2")
    retaining_ring_piece_2 = s3d.transform(retaining_ring_piece_2, x=0.02, y=46.78, z=8.49)
    return s3d.group(
        "part_a_body",
        twin_aperture_plate_piece,
        retaining_ring_piece_1,
        perforated_filter_piece_1,
        retaining_ring_piece_2,
    )


def sliding_filter_body(name):
    piece = perforated_filter(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=2.5)
    return s3d.group(name, piece)


def twin_aperture_plate(name, w=75.51, length=209.88, t=10, bore_d=50, pitch=93.92):
    plate = s3d.extrude(name, s3d.rect(w, length), t, both=True)
    s3d.hole(plate, bore_d, on=s3d.grid(1, 2, 0, pitch))
    return plate


def retaining_ring(name, outer_d=50, bore_d=46, thickness=3, width=55, ear_w=3):
    ring = s3d.extrude(name, s3d.circle(outer_d), thickness, both=True)
    s3d.hole(ring, bore_d)
    ears = s3d.at(
        s3d.extrude("ear", s3d.rect((width - outer_d) / 2 + 1, ear_w), thickness, both=True),
        x=outer_d / 2 + ((width - outer_d) / 2 - 1) / 2,
    )
    other = s3d.transform(s3d.copy(ears), mirror="x")
    s3d.join(ring, ears, other)
    return ring


def perforated_filter(
    name, diameter=50, thickness=5, outer_hole_d=6.5, middle_hole_d=6, inner_hole_d=5, center_hole_d=4
):
    plate = s3d.extrude(name, s3d.circle(diameter), thickness, both=True)
    s3d.hole(plate, outer_hole_d, on=s3d.ring(16, 19.75))
    s3d.hole(plate, middle_hole_d, on=s3d.ring(8, 12.5))
    s3d.hole(plate, inner_hole_d, on=s3d.ring(4, 6))
    s3d.hole(plate, center_hole_d)
    return plate
