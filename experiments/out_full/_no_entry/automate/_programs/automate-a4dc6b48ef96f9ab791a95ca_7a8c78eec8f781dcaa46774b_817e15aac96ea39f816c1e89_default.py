import math
import sand3d as s3d


def handheld_tool():
    main_housing = main_housing_body()
    first_wheel = wheel(main_housing, "first_wheel", x=20.51, y=5.04, z=85.02, rx=41.68, ry=-10.3, rz=-115)
    second_wheel = wheel(main_housing, "second_wheel", x=-20.98, y=-16.77, z=22.76, rx=137.3, ry=0.19, rz=53.86)
    third_wheel = wheel(main_housing, "third_wheel", x=37.92, y=-7.77, z=61.61, rx=157.74, ry=37.43, rz=109.68)
    fourth_wheel = wheel(main_housing, "fourth_wheel", x=-38.38, y=-3.96, z=46.17, rx=-28.68, ry=-33.11, rz=8.69)
    return s3d.assembly("handheld_tool", main_housing, first_wheel, second_wheel, third_wheel, fourth_wheel)


def wheel(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    wheel_body_obj = s3d.at(wheel_body(name), on=frame)
    s3d.joint(f"{name}_spin", wheel_body_obj, frame, kind="continuous")
    return wheel_body_obj


def main_housing_body():
    thin_plate_1 = s3d.transform(thin_plate("thin_plate_1"), x=-11.34, y=6.96, z=38.69, rx=50.66, ry=-18.14, rz=32.85)
    tool_housing_piece = s3d.transform(
        tool_housing("tool_housing"), x=0.03, y=2.52, z=49.49, rx=-28.68, ry=-33.11, rz=8.69
    )
    thin_plate_2 = s3d.transform(thin_plate("thin_plate_2"), x=-11.34, y=6.96, z=38.69, rx=50.66, ry=-18.14, rz=32.85)
    return s3d.group("main_housing", thin_plate_1, tool_housing_piece, thin_plate_2)


def wheel_body(name):
    piece = s3d.transform(adjustment_wheel(f"{name}_piece"), z=-0.97)
    return s3d.group(name, piece)


def thin_plate(name):
    return s3d.extrude(name, s3d.rect(13.07, 29.3), 0.1, both=True)


def adjustment_wheel(name, rim_d=16, bore_d=13.5, rim_h=4, web_w=3.2, web_h=2.57, pin_d=1.75, pin_l=6.35):
    rim_bottom = 1.37
    rim = s3d.extrude(name, s3d.circle(rim_d), rim_h, both=True)
    s3d.at(rim, z=rim_bottom + rim_h / 2)
    s3d.hole(rim, bore_d, depth=rim_h)
    web = s3d.extrude("web", s3d.rect(rim_d, web_w), web_h, both=True)
    s3d.at(web, z=rim_bottom + web_h / 2)
    cross = s3d.extrude("cross", s3d.rect(web_w, rim_d), web_h, both=True)
    s3d.at(cross, z=rim_bottom + web_h / 2)
    pin = s3d.extrude("pin", s3d.circle(pin_d), pin_l, both=True)
    s3d.at(pin, z=-2.2)
    neck = s3d.extrude("neck", s3d.circle(2.55), 0.8, both=True)
    s3d.at(neck, z=1.37 - 0.4)
    s3d.join(rim, web, cross, pin, neck)
    return rim


def tool_housing(
    name,
    w=104.8,
    d=25.09,
    h=40,
    edge_r=3,
    bore_d=1.67,
    recess_d=17.51,
    recess_depth=4.07,
    pitch=71.13,
    latch_w=6,
    latch_t=0.78,
):
    x0 = 1.1
    y0 = -0.22
    right = w / 2
    left = -right
    outline = s3d.poly(
        [
            (left + edge_r, -d / 2),
            (right - edge_r, -d / 2),
            s3d.tangent_arc((right, -d / 2 + edge_r)),
            (right, -d / 4),
            s3d.spline(
                [
                    (right, -d / 4),
                    (w * 0.46, -d * 0.03),
                    (w * 0.36, 0),
                    (w * 0.20, d * 0.41),
                    (w * 0.06, d * 0.495),
                    (-w * 0.08, d * 0.43),
                    (-w * 0.24, d * 0.13),
                    (-w * 0.40, 0),
                    (-w * 0.48, -d * 0.22),
                    (left, -d / 2 + edge_r),
                ]
            ),
            s3d.arc(center=(left + edge_r, -d / 2 + edge_r), r=edge_r, start=180, end=270),
        ]
    )
    body = s3d.extrude(name, outline, h, both=True)
    body = s3d.fillet(body, edge_r + 1, edges="top bottom")
    body = s3d.at(body, x=x0, y=y0)
    body = end_recesses(body, bore_d, recess_d, recess_depth, pitch, -9.41, h)
    return latch(body, w / 2 + x0 - edge_r - latch_w / 2, 6.44 - latch_t / 2, latch_w, latch_t, h - 2 * (edge_r + 2))


def end_recesses(ob, bore_d, recess_d, depth, pitch, y, h):
    top = s3d.Frame((1.125, y, h / 2))
    bottom = s3d.Frame((1.125, y, -h / 2), normal=(0, 0, -1))
    ob = s3d.hole(ob, recess_d, depth=depth, on=s3d.grid(2, 1, pitch, on=top))
    ob = s3d.hole(ob, recess_d, depth=depth, on=s3d.grid(2, 1, pitch, on=bottom))
    ob = s3d.hole(ob, bore_d, on=s3d.grid(2, 1, pitch, on=top))
    return ob


def latch(ob, x, y, w, t, h):
    tab = s3d.at(s3d.extrude("latch", s3d.rect(w, t), h, both=True), x=x, y=y)
    return s3d.join(ob, tab)
