import math
import sand3d as s3d


def rotary_linkage():
    crank = crank_body()
    drumstick_1_body = drumstick(crank, "drumstick_1_body", x=0.98, y=3.71, z=6.98)
    control_link_carrier = linkage(drumstick_1_body, "control_link_carrier", z=-5)
    return s3d.assembly("rotary_linkage", crank, drumstick_1_body, control_link_carrier)


def drumstick(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(drumstick_1_body(f"{name}_body"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def linkage(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    body = s3d.at(control_link_carrier_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", body, frame, kind="continuous")
    return body


def crank_body():
    piece = s3d.transform(crank_arm("crank_arm_piece"), x=-11.69, y=6.49, z=6.79, rx=180, rz=-12.4)
    return s3d.group("crank", piece)


def drumstick_1_body(name):
    a = s3d.transform(drumstick_1(f"{name}_drumstick_1"), x=12.26, z=2.99)
    b = s3d.transform(bearing_688zz(f"{name}_bearing_688zz"), z=-2.5)
    c = s3d.transform(cap_bushing(f"{name}_cap_bushing"))
    d = s3d.transform(bearing_retainer(f"{name}_bearing_retainer"), y=4.68, z=-5.4)
    return s3d.group(name, a, b, c, d)


def control_link_carrier_body(name):
    a = s3d.transform(cap_pin(f"{name}_cap_pin"), z=3)
    b = s3d.transform(control_link(f"{name}_control_link"), x=2.21, y=-10.26, z=-1, rz=12.18)
    return s3d.group(name, a, b)


# Part makers copied from the provided CAD definitions.
def drumstick_1(
    name,
    t=5.794,
    eye_d=23.81,
    eye_x=-12.26,
    tip_x=19.74,
    handle_w=10,
    blend_d=25.4,
    blend_x=4.83,
    bore_d=16,
    lip_d=13.97,
    lip_t=0.794,
    base_z=-7.994,
    rim_r=1.59,
):
    blend_y = (blend_d + handle_w) / 2
    a = math.degrees(math.atan2(blend_y, blend_x - eye_x))
    outline = s3d.poly(
        [
            (tip_x, handle_w / 2),
            (blend_x, handle_w / 2),
            s3d.arc(center=(blend_x, blend_y), r=blend_d / 2, start=270, end=180 + a),
            s3d.arc(center=(eye_x, 0), r=eye_d / 2, start=a, end=360 - a),
            s3d.arc(center=(blend_x, -blend_y), r=blend_d / 2, start=180 - a, end=90),
            (tip_x, -handle_w / 2),
            s3d.arc(center=(tip_x, 0), r=handle_w / 2, start=270, end=360 + 90),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, t), z=base_z)
    body = round_rim(body, eye_x, eye_d / 2, rim_r, t, lip_t, base_z, tip_x + handle_w / 2)
    eye_bore(body, eye_x, bore_d, lip_d, t - lip_t, base_z)
    mounting_holes(body, eye_x, tip_x, base_z + t - lip_t)
    return body


def round_rim(body, x, radius, fillet_r, height, lip_t, z, end):
    section = s3d.poly(
        [
            (0, 0),
            (radius, 0),
            (radius, height - fillet_r),
            s3d.arc(center=(radius - fillet_r, height - fillet_r), r=fillet_r, start=0, end=90),
            (0, height),
        ]
    )
    cap = s3d.at(s3d.revolve("rounded_eye", section), x=x, z=z)
    extension = s3d.at(s3d.box("rim_limit", end - x, radius * 2, height - lip_t), x=(x + end) / 2, z=z)
    return s3d.intersect(body, s3d.join(cap, extension))


def eye_bore(body, x, diameter, lip, depth, z):
    s3d.hole(body, lip, on=(x, 0))
    s3d.hole(body, diameter, depth=depth, on=s3d.Frame((x, 0, z), normal=(0, 0, -1)))


def mounting_holes(body, eye_x, tip_x, top_z, small_d=1.59, pitch_r=9.53, screw_d=3.3, spacing=12, sink_d=6.35):
    s3d.hole(body, small_d, on=s3d.ring(6, pitch_r, on=s3d.Frame((eye_x, 0, top_z))))
    s3d.hole(body, screw_d, on=s3d.grid(2, 1, spacing).move(x=tip_x - spacing / 2, z=top_z), csk=(sink_d, 90))


def bearing_688zz(name, d=16, bore=8, h=5):
    ob = s3d.extrude(name, s3d.circle(d), h, both=True)
    s3d.hole(ob, bore)
    s3d.chamfer(ob, (d - 14.73) / 2, edges="top bottom", angle=45)
    return ob


def cap_bushing(name):
    ob = s3d.extrude(name, s3d.circle(6), 10, both=True)
    s3d.hole(ob, 4)
    return ob


def bearing_retainer(
    name, w=23.81, d=14.45, t=0.79, hole_d=1.78, inner_d=13.97, end_d=5.08, hole_x=4.76, hole_y=3.57, end_angle=28
):
    r = w / 2
    er = end_d / 2
    ir = inner_d / 2
    cy = d / 2 - r
    pr = ir + er
    na = end_angle - 90
    nx = math.cos(math.radians(na))
    oa = na + math.degrees(math.acos((er + nx * pr) / r))
    outline = s3d.poly(
        [
            s3d.arc(center=(0, cy), r=r, start=oa, end=180 - oa),
            s3d.arc(center=(-pr, cy), r=er, start=270 - end_angle, end=360),
            s3d.arc(center=(0, cy), r=ir, start=180, end=0),
            s3d.arc(center=(pr, cy), r=er, start=180, end=270 + end_angle),
        ]
    )
    plate = s3d.extrude(name, outline, t, both=True)
    s3d.hole(plate, hole_d, on=s3d.grid(2, 1, 2 * hole_x, 0, on=s3d.Frame((0, hole_y, 0))))
    s3d.hole(plate, hole_d, on=s3d.grid(2, 1, 2 * pr, 0, on=s3d.Frame((0, cy, 0))))
    return plate


def crank_arm(
    name,
    pitch=12,
    pad_d=10,
    end_x=12.98,
    pad_x=-19.02,
    bottom=-5.02,
    top=5.44,
    web_top=-1.85,
    boss_d=8,
    end_d=12.7,
    bore=3.3,
    end_bore=6,
    bend_r=5.08,
    blend=3.81,
    pad_bottom=-0.91,
    boss_base=-0.2,
    boss_h=5,
    relief=6.35,
    counter_d=4.76,
    counter_depth=4.4,
    edge_r=0.51,
):
    second = pad_x + pitch
    bx = pad_x + 4
    bz = pad_bottom - bend_r
    ox = -6.69
    oz = bottom + bend_r
    flank = s3d.poly(
        [
            (pad_x - pad_d / 2, pad_bottom),
            (bx, pad_bottom),
            s3d.arc(center=(bx, bz), r=bend_r, start=90, end=40),
            s3d.arc(center=(ox, oz), r=bend_r, start=220, end=270),
            (end_x + end_d / 2, bottom),
            (end_x + end_d / 2, top),
            (pad_x - pad_d / 2, top),
        ]
    )
    arm = s3d.at(s3d.extrude(name, flank, pad_d, both=True), rx=90)
    outline = s3d.at(
        s3d.extrude("outline", s3d.slot(pitch + pad_d, pad_d), top - bottom), x=pad_x + pitch / 2, z=bottom
    )
    bridge = s3d.at(s3d.box("bridge", end_x - second, pad_d, top - bottom), x=(end_x + second) / 2, z=bottom)
    tip = s3d.at(s3d.cylinder("tip", end_d, top - bottom), x=end_x, z=bottom)
    s3d.join(outline, bridge, tip)
    s3d.intersect(arm, outline)
    round_ramp(arm, second, pad_d / 2, blend, web_top, top, end_x - second + end_d)
    flange = s3d.cylinder("flange", end_d, boss_base - bottom)
    s3d.chamfer(flange, edge_r, edges="top")
    s3d.fillet(flange, edge_r, edges="bottom")
    s3d.at(flange, x=end_x, z=bottom)
    boss = s3d.at(s3d.cylinder("boss", boss_d, boss_h), x=end_x, z=boss_base)
    s3d.join(arm, flange, boss)
    s3d.hole(arm, bore, on=s3d.grid(2, 1, pitch).move(x=pad_x + pitch / 2))
    s3d.hole(arm, bore, on=s3d.Frame((pad_x, 0, pad_bottom), normal=(0, 0, -1)), csk=(relief, 90))
    s3d.hole(arm, bore, on=s3d.Frame((pad_x + pitch, 0, bottom), normal=(0, 0, -1)), cbore=(counter_d, counter_depth))
    s3d.hole(arm, end_bore, on=(end_x, 0))
    return arm


def round_ramp(ob, x, r, blend, floor, top, reach):
    profile = s3d.poly(
        [
            (r, top + 1),
            (r, floor + blend),
            s3d.arc(center=(r + blend, floor + blend), r=blend, start=180, end=270),
            (reach, floor),
            (reach, top + 1),
        ]
    )
    tool = s3d.at(s3d.revolve("ramp_relief", profile), x=x)
    half = s3d.at(s3d.box("right_half", reach, 2 * reach, top - floor + 2), x=x + reach / 2, z=floor - 1)
    s3d.intersect(tool, half)
    s3d.cut(ob, tool)


def cap_pin(name):
    return s3d.at(s3d.extrude(name, s3d.circle(4), 10, both=True))


def control_link(name, width=12, length=33, thickness=2):
    sw = width * 2 / 3
    eye_d = width
    eye_y = 10.5
    end_y = -12.5
    shoulder_y = 3.76
    shank = s3d.extrude(name, s3d.rect(sw, shoulder_y - end_y), thickness, both=True)
    shank = s3d.at(shank, y=(shoulder_y + end_y) / 2)
    eye = s3d.at(s3d.extrude("eye", s3d.circle(eye_d), thickness, both=True), y=eye_y)
    cap = s3d.at(s3d.extrude("end", s3d.circle(sw), thickness, both=True), y=end_y)
    s3d.join(shank, eye, cap)
    s3d.hole(shank, 4, on=(0, eye_y))
    s3d.hole(shank, 2.5, on=(0, -4.5))
    s3d.hole(shank, 2.5, on=(0, end_y))
    return shank
