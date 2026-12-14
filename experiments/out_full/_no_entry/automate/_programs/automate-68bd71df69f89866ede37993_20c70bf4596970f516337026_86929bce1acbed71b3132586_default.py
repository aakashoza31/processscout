import math
import sand3d as s3d


def adjustable_crank():
    base_handle = base_handle_body()
    moving_handle = crank_arm(base_handle, "moving_handle", x=39.57, y=-54.05, z=8.82, rx=90, ry=7.56)
    sliding_pin = adjustment_pin(base_handle, "sliding_pin", x=49.53, y=-28.91, z=7.51, rx=92.56, rz=90)
    return s3d.assembly("adjustable_crank", base_handle, moving_handle, sliding_pin)


def crank_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    moving_handle = s3d.at(moving_handle_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", moving_handle, frame, kind="prismatic", range=(0, 11.9))
    return moving_handle


def adjustment_pin(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_pin = s3d.at(sliding_pin_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_pin, frame, kind="prismatic", range=(-88.4, 0.9))
    return sliding_pin


def base_handle_body():
    piece = s3d.at(base_crank("base_handle_piece"), x=0.02, y=-35.91, z=14.07, ry=7.56)
    return s3d.group("base_handle", piece)


def moving_handle_body(name):
    piece = s3d.transform(sliding_crank(f"{name}_piece"), x=-40, y=0, z=-60, rx=90)
    return s3d.group(name, piece)


def sliding_pin_body(name):
    piece = s3d.transform(link_pin(f"{name}_piece"), x=0, y=0, z=-6, ry=90)
    return s3d.group(name, piece)


def sliding_crank(name, w=100, d=120, t=15, neck_d=14, slider=7.8, bore_d=5, edge_r=5):
    cx = w / 2 - t * 2 / 3
    cy = -d / 2 + t * 2 / 3
    end_x = -w / 2 + t / 2
    end_y = -d / 2 + t / 2
    shoulder = -d / 12
    profile = s3d.poly(
        [
            (end_x, -d / 2),
            (cx, -d / 2),
            s3d.arc(center=(cx, cy), r=t * 2 / 3, start=270, end=360),
            (w / 2, shoulder),
            (cx - t * 2 / 3, shoulder),
            (cx - t * 2 / 3, cy + t * 2 / 3),
            s3d.arc(center=(cx - t, cy + t * 2 / 3), r=t / 3, start=0, end=-90),
            (end_x, -d / 2 + t),
            s3d.arc(center=(end_x, end_y), r=t / 2, start=90, end=270),
        ]
    )
    crank = s3d.extrude(name, profile, t, both=True)
    crank = round_crank(crank, edge_r)
    neck = s3d.at(s3d.extrude("neck", s3d.circle(neck_d), -shoulder, both=True), x=cx, y=shoulder / 2, rx=90)
    slider_ob = s3d.at(s3d.extrude("slider", s3d.rect(slider, d / 2), slider, both=True), x=cx, y=d / 4)
    slider_ob = cross_bore(slider_ob, bore_d, cx, d / 2 - t - slider / 2, slider)
    return s3d.join(crank, neck, slider_ob)


def round_crank(ob, r):
    return s3d.fillet(ob, r, edges="top bottom")


def cross_bore(ob, d, x, y, width):
    return s3d.hole(ob, d, on=s3d.Frame((x + width / 2, y, 0), normal=(1, 0, 0)))


def base_crank(name, w=100, d=60, t=15, arm=15, stem=20, radius=5, shaft_d=14, shaft_l=10, socket=8.5, cross_d=5):
    cx = w / 2 - stem / 2
    cy = -d / 2 + stem / 2
    lx = -w / 2 + arm / 2
    inner_x = cx - stem / 2 - radius
    inner_y = -d / 2 + arm + radius
    outline = s3d.poly(
        [
            (lx, -d / 2),
            (cx, -d / 2),
            s3d.arc(center=(cx, cy), r=stem / 2, start=270, end=360),
            (w / 2, d / 2 - shaft_l),
            (cx - stem / 2, d / 2 - shaft_l),
            (cx - stem / 2, inner_y),
            s3d.arc(center=(inner_x, inner_y), r=radius, start=0, end=-90),
            (lx, -d / 2 + arm),
            s3d.arc(center=(lx, -d / 2 + arm / 2), r=arm / 2, start=90, end=270),
        ]
    )
    body = s3d.extrude(name, outline, t, both=True)
    body = s3d.fillet(body, radius, edges="top bottom")
    body = add_socket(body, cx, d / 2, shaft_d, shaft_l, socket, cy)
    body = s3d.hole(body, cross_d, on=s3d.Frame((w / 2, shaft_d / 2, 0), normal=(1, 0, 0)), depth=stem / 2)
    return body


def add_socket(body, x, end_y, diameter, length, square, bottom):
    boss = s3d.at(s3d.cylinder("socket_boss", diameter, length), x=x, y=end_y, z=0, rx=90)
    body = s3d.join(body, boss)
    return s3d.pocket(
        body, s3d.rect(square, square), depth=end_y - bottom, on=s3d.Frame((x, end_y, 0), normal=(0, 1, 0))
    )


def link_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(4.5), 12.0, both=True), ry=90)
