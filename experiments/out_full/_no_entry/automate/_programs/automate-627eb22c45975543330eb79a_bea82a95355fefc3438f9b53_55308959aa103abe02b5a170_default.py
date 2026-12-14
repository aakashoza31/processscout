import math
import sand3d as s3d


def bracket_mount():
    mounting_base = mounting_base_body()
    fastener = spinning_fastener(mounting_base, "fastener", x=8.71, y=0.03, z=66, rz=41.22)
    return s3d.assembly("bracket_mount", mounting_base, fastener)


def spinning_fastener(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    fastener = s3d.at(fastener_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", fastener, frame, kind="continuous")
    return fastener


def mounting_base_body():
    spacer = s3d.transform(cylindrical_spacer("cylindrical_spacer"), x=8.71, y=0.03, z=41, rx=0, ry=0, rz=0)
    bracket = s3d.transform(angle_bracket("angle_bracket"), x=-0.02, y=0.03, z=44.57, rx=0, ry=0, rz=0)
    return s3d.group("mounting_base", spacer, bracket)


def fastener_body(name):
    piece = s3d.transform(socket_head_screw(f"{name}_piece"), x=0, y=0, z=-28.5, rx=90, ry=0, rz=-41.22)
    return s3d.group(name, piece)


def socket_head_screw(name, shaft_d=12, length=49.5, head_d=18, head_h=9, thread_d=8.05):
    main = s3d.at(s3d.extrude("main shaft", s3d.circle(shaft_d), length, both=True), rx=90, y=3.75)
    thread = s3d.at(s3d.extrude("thread end", s3d.circle(thread_d), 13.31, both=True), rx=90, y=-29.155)
    neck = s3d.at(s3d.extrude("neck", s3d.circle(10), 11.55, both=True), rx=90, y=-30.13)
    bridge = s3d.at(s3d.extrude("neck shoulder", s3d.circle(10), 4, both=True), rx=90, y=-22.5)
    tip = s3d.at(s3d.extrude("tip", s3d.circle(thread_d), 1.6, both=True), rx=90, y=-36.7)
    head = s3d.at(s3d.extrude("head", s3d.circle(head_d), head_h, both=True), rx=90, y=33)
    body = s3d.join(main, thread, neck, bridge, tip, head)
    socket = s3d.at(s3d.extrude("hex socket", s3d.polygon(6, 6.8), 5), rx=90, y=37.5)
    return s3d.cut(body, socket)


def cylindrical_spacer(name):
    ob = s3d.extrude(name, s3d.circle(50.8), 50.0, both=True)
    s3d.hole(ob, 12.7)
    return s3d.at(ob)


def angle_bracket(
    name,
    w=127,
    d=76.2,
    h=76.2,
    t=9.53,
    wall=6.35,
    end_r=4.8,
    bore=8.5,
    bore_x=8.73,
    hole_d=5.61,
    sink_d=10.44,
    pitch_r=31.75,
    sink_angle=82,
):
    x = w / 2
    z = h / 2
    upright = -x + wall
    floor = -z + t
    outline = s3d.poly(
        [
            (-x, -z),
            (x, -z),
            (x, floor - end_r),
            s3d.arc(center=(x - end_r, floor - end_r), r=end_r, start=0, end=90),
            (upright, floor),
            (upright, z - end_r),
            s3d.arc(center=(upright - end_r, z - end_r), r=end_r, start=0, end=90),
            (-x, z),
        ]
    )
    body = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    body = base_bore(body, bore, bore_x, floor, t)
    body = mounting_holes(body, hole_d, sink_d, sink_angle, upright, wall, pitch_r)
    return body


def base_bore(body, diameter, x, z, depth):
    return s3d.hole(body, diameter, depth=depth, on=s3d.Frame((x, 0, z)))


def mounting_holes(body, diameter, sink, angle, x, wall, radius):
    face = s3d.Frame((x, 0, wall), normal=(1, 0, 0))
    return s3d.hole(body, diameter, depth=wall, csk=(sink, angle), on=s3d.ring(4, radius, start=45, on=face))
