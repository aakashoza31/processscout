import math
import sand3d as s3d


def handheld_keypad():
    housing = housing_body()
    button_carriage = carriage(housing, "button_carriage", x=0.02, y=-0.53, z=13.14)
    return s3d.assembly("handheld_keypad", housing, button_carriage)


def carriage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    button_carriage = s3d.at(button_carriage_body(name), on=frame)
    s3d.joint("button_carriage_slide", button_carriage, frame, kind="prismatic", range=(-2.5, 0))
    return button_carriage


def housing_body():
    keypad_housing_piece = s3d.transform(keypad_housing("keypad_housing"), x=0.02, y=0.05, z=6.33, rx=0, ry=0, rz=0)
    return s3d.group("housing", keypad_housing_piece)


def button_carriage_body(name):
    button_carriage_piece = s3d.transform(button_panel("button_carriage_piece"), x=0, y=0, z=-5.58, rx=0, ry=0, rz=0)
    return s3d.group(name, button_carriage_piece)


def button_panel(name, w=33, l=66.5, h=10.16):
    rim = w / 16
    recess_depth = h / 20
    base = s3d.extrude(name, s3d.rect(w, l, r=w / 25), h, both=True)
    cavity = s3d.extrude("panel recess", s3d.rect(w - 2 * rim, l - 2 * rim), recess_depth)
    cavity = s3d.at(cavity, z=h / 2 - recess_depth)
    s3d.cut(base, cavity)
    return base


def keypad_housing(
    name, w=71, length=118.5, t=12.7, wall=2, radius=8, tray_w=39, tray_l=72.5, tray_r=4, notch=20, post_d=6, bore_d=2.5
):
    case = rounded_cap(name, w, length, t, radius, radius, -t / 2)
    cavity = rounded_cap("cavity", w - 2 * wall, length - 2 * wall, t - wall, radius - wall, radius - wall, -t / 2)
    case = s3d.cut(case, cavity)
    tray = s3d.extrude("tray", s3d.rect(tray_w, tray_l, r=tray_r), t, both=True)
    case = s3d.join(case, tray)
    case = s3d.pocket(
        case, s3d.rect(tray_w - 2 * wall, tray_l - 2 * wall, r=tray_r - wall), depth=t - wall, on=s3d.bbox(case, "+Z")
    )
    case = s3d.pocket(
        case, s3d.rect(notch, wall * 2), depth=t - wall, on=s3d.bbox(case, "+Z").move(y=-(tray_l - wall) / 2)
    )
    return add_posts(case, w - 2 * radius, length - 2 * radius, post_d, bore_d, t - wall, -t / 2)


def rounded_cap(name, w, length, height, radius, roundover, bottom):
    ob = s3d.extrude(name, s3d.rect(w, length, r=radius), height)
    ob = s3d.fillet(ob, roundover, edges="top")
    return s3d.at(ob, z=bottom)


def add_posts(ob, px, py, diameter, bore, height, bottom):
    post = s3d.cylinder("post", diameter, height)
    post = s3d.hole(post, bore)
    posts = s3d.at(post, on=s3d.grid(2, 2, px, py), z=bottom)
    return s3d.join(ob, posts)
