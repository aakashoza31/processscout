import math
import sand3d as s3d


def shaft_support():
    support = support_body()
    spindle = sliding_spinning_spindle(support, "spindle", x=-0.02, y=0.02, z=30.02, rx=-90)
    return s3d.assembly("shaft_support", support, spindle)


def sliding_spinning_spindle(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    spindle = s3d.at(spindle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", spindle, frame, kind="prismatic", range=(-20, 20))
    s3d.joint(f"{name}_spin", spindle, frame, kind="continuous")
    return spindle


def support_body():
    pillow_block_piece = pillow_block("pillow_block")
    pillow_block_piece = s3d.transform(pillow_block_piece, x=-0.02, y=0.02, z=26.27)
    return s3d.group("support", pillow_block_piece)


def spindle_body(name):
    piece = shaft(f"{name}_piece")
    piece = s3d.transform(piece, x=0, y=0, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def pillow_block(
    name,
    length=110,
    depth=30,
    height=52.5,
    foot_t=10,
    boss_d=45,
    bore_d=30.5,
    web_r=10,
    hole_d=9,
    hole_pitch=84.92,
    bevel=1,
):
    bottom = -height / 2
    foot_top = bottom + foot_t
    center = height / 2 - boss_d / 2
    web_z = foot_top + web_r
    web_x = math.sqrt((boss_d / 2 + web_r) ** 2 - (center - web_z) ** 2)
    angle = math.degrees(math.atan2(web_z - center, web_x))
    outline = s3d.poly(
        [
            (-length / 2, bottom),
            (length / 2, bottom),
            (length / 2, foot_top),
            (web_x, foot_top),
            s3d.arc(center=(web_x, web_z), r=web_r, start=270, end=180 + angle),
            s3d.arc(center=(0, center), r=boss_d / 2, start=angle, end=180 - angle),
            s3d.arc(center=(-web_x, web_z), r=web_r, start=-angle, end=-90),
            (-length / 2, foot_top),
        ]
    )
    body = s3d.extrude(name, outline, depth, both=True)
    s3d.chamfer(body, bevel, edges="top bottom")
    body = s3d.at(body, rx=90)
    bearing_bore(body, bore_d, depth, center)
    mounting_holes(body, hole_d, hole_pitch)
    return body


def bearing_bore(body, diameter, depth, center):
    return s3d.hole(body, diameter, on=s3d.Frame((0, -depth / 2, center), (0, -1, 0)))


def mounting_holes(body, diameter, pitch):
    return s3d.hole(body, diameter, on=s3d.grid(2, 1, pitch))


def shaft(name):
    return s3d.at(s3d.extrude(name, s3d.circle(30.0), 200.0, both=True), rx=90)
