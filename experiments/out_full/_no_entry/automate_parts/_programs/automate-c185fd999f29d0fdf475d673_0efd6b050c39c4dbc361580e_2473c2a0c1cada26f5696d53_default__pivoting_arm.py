import math

import sand3d as s3d


def pivoting_arm_alone():
    b0 = pivoting_arm_body()
    return s3d.assembly("pivoting_arm_alone", b0)


def pivoting_arm_body():
    return s3d.group(
        "pivoting_arm_body",
        s3d.transform(pivoting_arm("pivoting_arm"), x=0, y=0, z=7, rx=0, ry=0, rz=0),
    )


def pivoting_arm(name, w=221, d=155.5, t=14, wall=2.5, rail_depth=19.5, bore=9):
    rear = -d / 2 + 25
    front = rear + rail_depth
    rail = s3d.at(
        s3d.extrude(name, s3d.rect(w, rail_depth, r=7), t, both=True), y=(rear + front) / 2
    )
    brace_outline = s3d.poly(
        [
            (-48, front),
            s3d.arc(center=(-48, front + 20), r=20, start=-90, end=-22.5),
            (11, d / 2),
            (35, d / 2),
            (35, front + 20),
            s3d.arc(center=(55, front + 20), r=20, start=180, end=270),
        ]
    )
    brace = s3d.at(s3d.extrude("brace", brace_outline, wall), z=-t / 2)
    opening = s3d.poly([(-31, front - 6), (29, front - 6), (29, 72), (14, 72)], fillet=6)
    s3d.pocket(brace, opening)
    s3d.join(rail, brace)
    channel(rail, w, bore, rear + bore, front, wall, t)
    pivot_ears(rail, rear, t)
    catch = s3d.at(s3d.extrude("catch", s3d.rect(26, 6.25), 10), x=22, y=d / 2 - 6.25 / 2, z=-t / 2)
    s3d.hole(catch, bore, on=s3d.Frame((9, 71.5, 0), (1, 0, 0)))
    s3d.join(rail, catch)
    return rail


def channel(ob, w, bore, axis_y, front, wall, t):
    s3d.hole(ob, bore, on=s3d.Frame((-w / 2, axis_y, 0), (1, 0, 0)))
    tool = s3d.at(
        s3d.extrude("channel_open", s3d.rect(w - 18, front - axis_y + 2), bore, both=True),
        y=(front + axis_y) / 2 + 1,
    )
    s3d.cut(ob, tool)
    s3d.hole(ob, bore, on=s3d.grid(2, 1, w - 18).move(y=front).turn(rx=90), depth=10.5)
    s3d.pocket(ob, s3d.rect(w - 38, 25, r=wall), depth=wall, on=s3d.Frame((0, front + 3, t / 2)))


def pivot_ears(ob, rear, t):
    lug = s3d.at(s3d.extrude("lug", s3d.rect(36.24, 10.62), t, both=True), y=rear - 10.62 / 2)
    s3d.hole(lug, 21.25, on=s3d.grid(2, 1, 36.24).move(y=-63.37))
    stem = s3d.at(s3d.extrude("stem", s3d.rect(9, 7.38), t, both=True), y=(-63.37 - 70.75) / 2)
    tip = s3d.at(s3d.extrude("ear_round", s3d.circle(t), 9, both=True), rx=90, ry=90, y=-70.75)
    s3d.join(lug, stem, tip)
    s3d.pocket(lug, s3d.rect(3.5, 40), on=s3d.Frame((0, rear - 20, t / 2)))
    s3d.hole(lug, 5.5, on=s3d.Frame((-t, -70.75, 0), (1, 0, 0)))
    s3d.join(ob, lug)
