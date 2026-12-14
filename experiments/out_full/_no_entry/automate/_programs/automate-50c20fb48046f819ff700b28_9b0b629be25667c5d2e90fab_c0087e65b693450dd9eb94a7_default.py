import math
import sand3d as s3d


def c_clamp():
    part_a = part_a_body()
    upper_clamp_arm = clamp_arm(part_a, "upper_clamp_arm", x=-0.85, z=58.97, rx=-90)
    screw_shaft = shaft(part_a, "screw_shaft", x=-12.85, z=78.97, rx=-90, ry=46.82, rz=90)
    lower_clamp_arm = clamp_arm(part_a, "lower_clamp_arm", x=-0.85, z=98.97, rx=90)
    return s3d.assembly("c_clamp", part_a, upper_clamp_arm, screw_shaft, lower_clamp_arm)


def clamp_arm(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    clamp_arm = s3d.at(clamp_arm_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", clamp_arm, frame, kind="continuous")
    return clamp_arm


def shaft(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    shaft = s3d.at(screw_shaft_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_spin", shaft, frame, kind="continuous")
    return shaft


def part_a_body():
    clamp_saddle_piece = s3d.transform(clamp_saddle("clamp_saddle_piece"), x=-0.85, y=0, z=78.97, rx=0, ry=0, rz=0)
    return s3d.group("part_a_body", clamp_saddle_piece)


def clamp_arm_body(name):
    clamp_arm_piece = s3d.transform(curved_clamp_arm(f"{name}_piece"), x=42.96, y=25.18, z=0, rx=90, ry=0, rz=0)
    return s3d.group(name, clamp_arm_piece)


def screw_shaft_body(name):
    screw_shaft_piece = s3d.transform(lead_screw(f"{name}_piece"), x=0, y=0, z=-6, rx=-90, ry=0, rz=0)
    return s3d.group(name, screw_shaft_piece)


def clamp_saddle(name, w=24, d=24, h=64, bore_d=14, pin_d=6.8):
    t = 6
    cheek_y = (d - t) / 2
    pin_z = h / 2 - w / 2
    cheek = s3d.extrude("cheek", s3d.rect(w, h, r=w / 2), t, both=True)
    a = s3d.at(s3d.copy(cheek), y=cheek_y, rx=90)
    b = s3d.at(s3d.copy(cheek), y=-cheek_y, rx=90)
    web = s3d.extrude("web", s3d.rect(w, 2 * cheek_y), 24, both=True)
    body = s3d.join(web, a, b)
    s3d.hole(body, bore_d, on=s3d.Frame((0, 0, 0), normal=(1, 0, 0)))
    fa = s3d.Frame((0, cheek_y, 0), normal=(0, 1, 0))
    fb = s3d.Frame((0, -cheek_y, 0), normal=(0, -1, 0))
    s3d.hole(body, pin_d, on=s3d.grid(1, 2, 0, 2 * pin_z, on=fa))
    s3d.hole(body, pin_d, on=s3d.grid(1, 2, 0, 2 * pin_z, on=fb))
    return body


def curved_clamp_arm(name, w=111.72, t=10, h=67.67, eye_d=8.7, edge_r=2):
    eye = (-42.96, 25.18)
    inner = (-2.96, eye[1])
    bowl = (14.2, 64.6)
    heel = (-12.57, 15.18)
    outer = (inner[0], 74.4)
    tip = (47.04, -2.82)
    cap = 8
    ri = 32
    rb = 75
    rh = 40
    ro = 100
    a = direction(heel, eye)
    b = direction(outer, heel)
    c = direction(outer, tip)
    d = direction(bowl, tip)
    e = direction(bowl, inner)
    outline = s3d.poly(
        [
            (eye[0] + cap, eye[1]),
            s3d.arc(center=eye, r=cap, start=0, end=a),
            s3d.arc(center=heel, r=rh, start=a, end=b + 360),
            s3d.arc(center=outer, r=ro, start=b, end=c),
            s3d.arc(center=tip, r=cap, start=c, end=90),
            (tip[0], tip[1]),
            s3d.arc(center=bowl, r=rb, start=d, end=e),
            s3d.arc(center=inner, r=ri, start=e, end=-180),
        ]
    )
    arm = s3d.extrude(name, outline, t, both=True)
    arm = s3d.hole(arm, eye_d, on=eye)
    arm = round_edges(arm, edge_r)
    return s3d.at(arm, rx=90)


def direction(a, b):
    return math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))


def round_edges(arm, r):
    return s3d.fillet(arm, r, edges="top bottom")


def lead_screw(name, length=149.68, head_width=16.3, head_length=22, shaft_d=11.5, pitch=5):
    head_height = 16.14
    core_d = shaft_d * 0.91
    head = s3d.at(s3d.extrude("head", s3d.rect(head_width, head_length, r=1.2), head_height, both=True), y=-80)
    threaded = s3d.transform(s3d.at(s3d.thread("threaded_shaft", shaft_d, length, pitch), rx=-90), y=-68.68)
    core = s3d.transform(s3d.at(s3d.cylinder("thread_core", core_d, length), rx=-90), y=-68.68)
    end_shaft = s3d.transform(s3d.at(s3d.cylinder("end_shaft", 10, 5), rx=-90), y=81)
    tip = s3d.transform(s3d.at(s3d.cone("tip", 5.77, 5, d2=0), rx=-90), y=86)
    s3d.join(head, threaded, core, end_shaft, tip)
    return head
