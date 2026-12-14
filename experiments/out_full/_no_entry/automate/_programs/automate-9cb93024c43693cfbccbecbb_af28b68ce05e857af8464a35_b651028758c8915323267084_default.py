import math
import sand3d as s3d


def sliding_plate_assembly():
    base_plate = base_plate_body()
    moving_plate = plate(base_plate, "moving_plate", x=-20, y=20, z=50.95)
    return s3d.assembly("sliding_plate_assembly", base_plate, moving_plate)


def plate(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_plate = s3d.at(moving_plate_body(name), on=frame)
    s3d.joint(f"{name}_slide", moving_plate, frame, kind="prismatic", range=(-43, 0))
    return moving_plate


def base_plate_body():
    mounting_plate_2 = mounting_plate("mounting_plate_2")
    mounting_plate_2 = s3d.transform(mounting_plate_2, x=0, y=0, z=4, rx=0, ry=0, rz=0)
    return s3d.group("base_plate", mounting_plate_2)


def moving_plate_body(name):
    moving_plate_piece = mounting_plate(f"{name}_piece")
    moving_plate_piece = s3d.transform(moving_plate_piece, x=20, y=-20, z=-4, rx=0, ry=0, rz=0)
    return s3d.group(name, moving_plate_piece)


def mounting_plate(name, width=60, depth=60, thickness=8, small_bore=10, center_bore=20, edge_radius=6.915):
    plate = rounded_plate(name, width, depth, thickness, edge_radius)
    s3d.hole(plate, center_bore)
    s3d.hole(plate, small_bore, on=s3d.grid(2, 1, width - 2 * small_bore).move(y=depth / 2 - small_bore))
    return plate


def rounded_plate(name, width, depth, thickness, radius):
    cy = -depth / 2 + radius
    cz = thickness / 2 - radius
    outline = s3d.poly(
        [
            (-depth / 2, -thickness / 2),
            (depth / 2, -thickness / 2),
            (depth / 2, thickness / 2),
            (cy, thickness / 2),
            s3d.arc(center=(cy, cz), r=radius, start=90, end=180),
        ]
    )
    return s3d.at(s3d.extrude(name, outline, width, both=True), rx=90, rz=90)
