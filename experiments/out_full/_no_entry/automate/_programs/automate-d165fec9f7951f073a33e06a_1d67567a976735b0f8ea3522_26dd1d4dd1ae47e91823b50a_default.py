import math
import sand3d as s3d


def perforated_indexing_fixture():
    anchor_pin = anchor_pin_body()
    mounting_plate_carriage = mounting_base(anchor_pin, "mounting_plate_carriage", x=49.45, y=-73.86, z=-0.02)
    index_plate_carriage = indexing_plate(anchor_pin, "index_plate_carriage", x=49.45, y=-73.86, z=76.18)
    lower_guide_pin = guide_pin_set(mounting_plate_carriage, "lower_guide_pin", x=-123.31, y=123.31, rx=-180)
    left_guide_pin = guide_pin_set(index_plate_carriage, "left_guide_pin", x=-32.05, y=161.11)
    right_guide_pin = guide_pin_set(index_plate_carriage, "right_guide_pin", x=37.8, y=91.26)
    return s3d.assembly(
        "perforated_indexing_fixture",
        anchor_pin,
        mounting_plate_carriage,
        index_plate_carriage,
        lower_guide_pin,
        left_guide_pin,
        right_guide_pin,
    )


def mounting_base(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(mounting_plate_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(0, 63.5))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def indexing_plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(index_plate_carriage_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-63.5, 0))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def guide_pin_set(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(guide_pin_body(name), on=frame)
    s3d.joint(f"{name}_slide", body, frame, kind="prismatic", range=(-7.6, 7.6))
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def anchor_pin_body():
    piece = guide_pin("guide_pin_1")
    piece = s3d.transform(piece, x=49.45, y=-73.86, z=38.08)
    return s3d.group("anchor_pin", piece)


def mounting_plate_carriage_body(name):
    piece = mounting_plate(f"{name}_piece")
    piece = s3d.transform(piece, x=-49.41, y=73.9, z=6.35)
    return s3d.group(name, piece)


def index_plate_carriage_body(name):
    piece = slotted_index_plate(f"{name}_piece")
    piece = s3d.transform(piece, x=-49.39, y=73.92, z=-6.35)
    return s3d.group(name, piece)


def guide_pin_body(name):
    piece = guide_pin(f"{name}_piece")
    piece = s3d.transform(piece, z=-38.1)
    return s3d.group(name, piece)


def guide_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(12.7), 76.2, both=True))


def mounting_plate(name, d=228.56, t=12.7, hole_d=12.7):
    plate = s3d.extrude(name, s3d.circle(d), t, both=True)
    s3d.hole(plate, hole_d, on=[(17.36, 87.21), (87.21, 17.36), (49.41, -73.9), (-73.9, 49.41)])
    return plate


def slotted_index_plate(name, d=228.52, t=12.7, hole_d=12.7, bore_d=76.2, cluster_r=28.575):
    r = d / 2
    inner = bore_d / 2
    pitch = bore_d
    outline = s3d.poly(
        [
            (0, -r),
            s3d.arc(center=(0, 0), r=r, start=270, end=540),
            s3d.arc(center=(-pitch, 0), r=inner, start=180, end=360),
            s3d.arc(center=(0, 0), r=inner, start=180, end=-90),
            s3d.arc(center=(0, -pitch), r=inner, start=90, end=270),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    cluster_holes(plate, hole_d, pitch, cluster_r)
    return plate


def cluster_holes(plate, diameter, pitch, radius):
    for frame in s3d.ring(5, pitch, start=-90, angle=270):
        s3d.hole(plate, diameter, on=s3d.ring(10, radius, on=frame))
        s3d.hole(plate, diameter, on=s3d.ring(4, diameter, on=frame))
    s3d.hole(plate, diameter, on=s3d.ring(4, pitch + diameter, start=-67.5, angle=202.5))
