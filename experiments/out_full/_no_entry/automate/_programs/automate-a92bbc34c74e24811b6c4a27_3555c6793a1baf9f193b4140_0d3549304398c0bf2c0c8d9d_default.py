import math
import sand3d as s3d


def hinge():
    hinge_left_leaf = hinge_left_leaf_body()
    hinge_right_leaf = leaf(hinge_left_leaf, "hinge_right_leaf", x=0.25, y=3.47, z=27.11)
    return s3d.assembly("hinge", hinge_left_leaf, hinge_right_leaf)


def leaf(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    hinge_right_leaf = s3d.at(hinge_right_leaf_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", hinge_right_leaf, frame, kind="continuous")
    return hinge_right_leaf


def hinge_left_leaf_body():
    hinge_leaf_1 = s3d.transform(hinge_leaf("hinge_leaf_1"), x=-11, y=3.47, z=18.11)
    return s3d.group("hinge_left_leaf", hinge_leaf_1)


def hinge_right_leaf_body(name):
    hinge_right_leaf_piece = s3d.transform(hinge_leaf(f"{name}_piece"), x=10.69, y=-3.5, z=-9, rz=-18.12)
    return s3d.group(name, hinge_right_leaf_piece)


def hinge_leaf(
    name,
    width=27.99,
    thick=5.41,
    height=36.16,
    axis_pitch=22.5,
    barrel_d=5.25,
    web_edge=8.29,
    web_top=1.5,
    pin_d=2.62,
    pin_length=5.25,
    hole_d=3,
    mouth_d=4.5,
):
    h = height - (thick - barrel_d)
    r = barrel_d / 2
    web = s3d.at(
        s3d.extrude(name, s3d.rect(2 * (web_edge + web_top), r + web_top, r=web_top), h, both=True),
        y=(web_top - r) / 2,
    )
    side = make_edge(axis_pitch / 2, r, web_edge, web_top, h)
    other = s3d.transform(s3d.copy(side), mirror="x")
    s3d.join(web, side, other)
    outline = diagonal_outline(width / 2 - (thick - barrel_d) / 2, web_edge, h, web_top)
    mask = s3d.at(s3d.extrude("outline", outline, thick * 2, both=True), rx=90)
    web = s3d.intersect(web, mask)
    web = add_pins(web, -axis_pitch / 2, pin_d, h / 4, pin_length, web_top)
    web = drill_ears(web, axis_pitch / 2, h / 4, hole_d, mouth_d, pin_length)
    return web


def make_edge(x, r, edge, top, h):
    roll = s3d.at(s3d.extrude("roll", s3d.circle(2 * r), h, both=True), x=x)
    bridge = s3d.at(
        s3d.extrude("bridge", s3d.rect(x - edge, r + top), h, both=True),
        x=(x + edge) / 2,
        y=(top - r) / 2,
    )
    return s3d.join(roll, bridge)


def diagonal_outline(outer, inner, h, corner):
    step = h / 4
    right_land = corner / 2
    left_land = 1
    reach = outer - inner
    return s3d.poly(
        [
            (-outer, -h / 2),
            (inner, -h / 2),
            (inner, -step - reach - right_land),
            (outer, -step - right_land),
            (outer, -step + right_land),
            (inner, -step + reach + right_land),
            (inner, step - reach - right_land),
            (outer, step - right_land),
            (outer, step + right_land),
            (inner, step + reach + right_land),
            (inner, h / 2),
            (-outer, h / 2),
            (-outer, step + left_land + reach),
            (-inner, step + left_land),
            (-inner, step - left_land),
            (-outer, step - left_land - reach),
            (-outer, -step + left_land + reach),
            (-inner, -step + left_land),
            (-inner, -step - left_land),
            (-outer, -step - left_land - reach),
        ]
    )


def add_pins(ob, x, d, pitch, length, shoulder):
    pin = s3d.at(s3d.extrude("pin", s3d.circle(d), length + 2 * shoulder, both=True), x=x, z=pitch)
    collar = s3d.at(s3d.cone("shoulder", d, shoulder / 2, d2=d + shoulder), x=x, z=pitch + length / 2)
    lower = s3d.transform(s3d.copy(collar), mirror="z", z=2 * pitch)
    s3d.join(pin, collar, lower)
    twin = s3d.transform(s3d.copy(pin), mirror="z")
    return s3d.join(ob, pin, twin)


def drill_ears(ob, x, pitch, d, mouth, length):
    frames = s3d.grid(1, 2, 0, 2 * pitch, on=s3d.Frame((x, 0, length / 2), normal=(0, -1, 0), up=(0, 0, 1))).turn(
        rx=-90
    )
    s3d.hole(ob, d, on=frames, depth=length, csk=(mouth, 90))
    return ob
