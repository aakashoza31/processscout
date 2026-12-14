import sand3d as s3d
import math


def two_post_fixture():
    plate_and_post = plate_and_post_body()
    adjustable_post = post(plate_and_post, "adjustable_post", x=-99.99, y=0.01, z=159.48)
    return s3d.assembly("two_post_fixture", plate_and_post, adjustable_post)


def post(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    adjustable_post = s3d.at(adjustable_post_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", adjustable_post, frame, kind="prismatic", range=(-5, 2.5))
    s3d.joint(f"{name}_spin", adjustable_post, frame, kind="continuous")
    return adjustable_post


def plate_and_post_body():
    guide_post_1 = s3d.transform(
        guide_post("plate_and_post_guide_post_1"), x=100.01, y=0.01, z=161.98, rx=90, ry=0, rz=0
    )
    three_hole_plate_piece = s3d.transform(
        three_hole_plate("plate_and_post_three_hole_plate"), x=0.01, y=0.01, z=13.98, rx=0, ry=0, rz=0
    )
    return s3d.group("plate_and_post", guide_post_1, three_hole_plate_piece)


def adjustable_post_body(name):
    piece = s3d.transform(guide_post(f"{name}_piece"), x=0, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def guide_post(name):
    return s3d.at(s3d.extrude(name, s3d.circle(50.0), 309.0, both=True), rx=90)


def three_hole_plate(name, length=280, width=90, thickness=28, bore=42, pitch=100):
    plate = s3d.extrude(name, s3d.rect(length, width, chamfer=16), thickness, both=True)
    s3d.hole(plate, bore, on=s3d.grid(3, 1, pitch))
    end_top = s3d.at(s3d.box("end_top_cut", length / 2 - 65, width, 3), x=-length / 4 - 32.5, z=12.5)
    s3d.cut(plate, end_top)
    return plate
