import math
import sand3d as s3d


def pivot_mount():
    bracket = bracket_body()
    rotating_sleeve = pivot_bushing(bracket, "rotating_sleeve", y=-9.95, z=20.53, rx=-90)
    return s3d.assembly("pivot_mount", bracket, rotating_sleeve)


def pivot_bushing(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    rotating_sleeve = s3d.at(rotating_sleeve_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", rotating_sleeve, frame, kind="continuous")
    return rotating_sleeve


def bracket_body():
    mounting_bracket_piece = mounting_bracket("mounting_bracket")
    mounting_bracket_piece = s3d.transform(mounting_bracket_piece, x=0, y=0.05, z=15.03, rx=0, ry=0, rz=0)
    return s3d.group("bracket", mounting_bracket_piece)


def rotating_sleeve_body(name):
    sleeve_piece = sleeve(f"{name}_piece")
    sleeve_piece = s3d.transform(sleeve_piece, x=0, y=0, z=10, rx=0, ry=0, rz=0)
    return s3d.group(name, sleeve_piece)


def mounting_bracket(
    name,
    w=92,
    d=20,
    h=30,
    hole_d=9,
    counter_d=14.25,
    counter_depth=8,
    end_margin=10,
    cross_d=18,
    cross_z=5.5,
):
    body = s3d.extrude(name, s3d.rect(w, d), h, both=True)
    mounting_holes(body, hole_d, counter_d, counter_depth, w - 2 * end_margin)
    transverse_bore(body, cross_d, cross_z)
    return body


def mounting_holes(body, diameter, counter_diameter, counter_depth, pitch):
    return s3d.hole(
        body,
        diameter,
        cbore=(counter_diameter, counter_depth),
        on=s3d.grid(2, 1, pitch, on=body.face("top")),
    )


def transverse_bore(body, diameter, height):
    return s3d.hole(body, diameter, on=s3d.bbox(body, "-Y").move(y=height))


def sleeve(name):
    ob = s3d.extrude(name, s3d.circle(18.0), 20.0, both=True)
    s3d.hole(ob, 12.0)
    return s3d.at(ob)
