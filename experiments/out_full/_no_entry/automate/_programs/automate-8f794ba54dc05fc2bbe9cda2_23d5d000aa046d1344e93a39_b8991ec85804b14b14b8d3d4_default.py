import math
import sand3d as s3d


def circular_cover():
    housing = housing_body()
    cover = sliding_spinning_cover(housing, "cover", x=0.04, y=-0.01, z=8)
    return s3d.assembly("circular_cover", housing, cover)


def sliding_spinning_cover(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    cover = s3d.at(cover_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", cover, frame, kind="prismatic", range=(0, 7.5))
    s3d.joint(f"{name}_spin", cover, frame, kind="continuous")
    return cover


def housing_body():
    bezel_piece = s3d.transform(bezel("housing_bezel"), z=11.75)
    return s3d.group("housing", bezel_piece)


def cover_body(name):
    cover_plate_piece = s3d.transform(cover_plate(f"{name}_cover_plate"), z=-2.6)
    seal_ring_piece = s3d.transform(seal_ring(f"{name}_seal_ring"), z=-4, rx=180)
    return s3d.group(name, cover_plate_piece, seal_ring_piece)


def bezel(name, outer=89.6, inner=79.5, thickness=7.5, hole_d=2, hole_radius=42.6):
    ring = s3d.extrude(name, s3d.circle(outer), thickness, both=True)
    s3d.hole(ring, inner, depth=thickness)
    s3d.hole(ring, hole_d, depth=thickness, on=s3d.ring(4, hole_radius, start=45))
    return ring


def cover_plate(name):
    return s3d.at(s3d.extrude(name, s3d.circle(80.0), 5.0, both=True))


def seal_ring(
    name,
    outer_d=89.6,
    bore_d=70,
    thickness=8,
    lower_bore_d=80,
    fillet_r=5,
    shoulder_z=1.1,
    hole_d=1.6,
    hole_radius=42.6,
    hole_depth=5.4,
):
    bottom = -thickness / 2
    top = thickness / 2
    radius = outer_d / 2
    tangent_z = top - fillet_r
    profile = s3d.poly(
        [
            (lower_bore_d / 2, bottom),
            (radius, bottom),
            (radius, tangent_z),
            s3d.arc(center=(radius - fillet_r, tangent_z), r=fillet_r, start=0, end=90),
            (bore_d / 2, top),
            (bore_d / 2, shoulder_z),
            (lower_bore_d / 2, shoulder_z),
        ]
    )
    part = s3d.revolve(name, profile)
    drill_pattern(part, hole_d, hole_radius, hole_depth)
    return part


def drill_pattern(part, diameter, radius, depth):
    return s3d.hole(part, diameter, depth=depth, on=s3d.ring(4, radius, start=45, on=s3d.bbox(part, "-Z")))
