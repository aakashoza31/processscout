import math

import sand3d as s3d


def crank_arm_alone():
    b0 = crank_arm_body()
    return s3d.assembly("crank_arm_alone", b0)


def crank_arm_body():
    return s3d.group(
        "crank_arm_body",
        s3d.transform(crank_arm("crank_arm"), x=0, y=0, z=5.49, rx=0, ry=0, rz=0),
    )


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
    bend_x = pad_x + 4
    bend_z = pad_bottom - bend_r
    outer_x = -6.69
    outer_z = bottom + bend_r
    flank = s3d.poly(
        [
            (pad_x - pad_d / 2, pad_bottom),
            (bend_x, pad_bottom),
            s3d.arc(center=(bend_x, bend_z), r=bend_r, start=90, end=40),
            s3d.arc(center=(outer_x, outer_z), r=bend_r, start=220, end=270),
            (end_x + end_d / 2, bottom),
            (end_x + end_d / 2, top),
            (pad_x - pad_d / 2, top),
        ]
    )
    arm = s3d.at(s3d.extrude(name, flank, pad_d, both=True), rx=90)
    outline = s3d.at(
        s3d.extrude("outline", s3d.slot(pitch + pad_d, pad_d), top - bottom),
        x=pad_x + pitch / 2,
        z=bottom,
    )
    bridge = s3d.at(
        s3d.box("bridge", end_x - second, pad_d, top - bottom), x=(end_x + second) / 2, z=bottom
    )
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
    drill_pad(arm, bore, pad_x, pitch, pad_bottom, bottom, relief, counter_d, counter_depth)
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
    half = s3d.at(
        s3d.box("right_half", reach, 2 * reach, top - floor + 2), x=x + reach / 2, z=floor - 1
    )
    s3d.intersect(tool, half)
    s3d.cut(ob, tool)


def drill_pad(ob, d, x, pitch, z, bottom, relief, counter_d, counter_depth):
    s3d.hole(ob, d, on=s3d.grid(2, 1, pitch).move(x=x + pitch / 2))
    s3d.hole(ob, d, on=s3d.Frame((x, 0, z), normal=(0, 0, -1)), csk=(relief, 90))
    s3d.hole(
        ob,
        d,
        on=s3d.Frame((x + pitch, 0, bottom), normal=(0, 0, -1)),
        cbore=(counter_d, counter_depth),
    )
