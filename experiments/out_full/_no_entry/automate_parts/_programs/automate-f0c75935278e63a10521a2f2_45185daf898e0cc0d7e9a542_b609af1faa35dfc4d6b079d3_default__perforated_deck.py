import math

import sand3d as s3d


def perforated_deck_alone():
    b0 = perforated_deck_body()
    return s3d.assembly("perforated_deck_alone", b0)


def perforated_deck_body():
    return s3d.group(
        "perforated_deck_body",
        s3d.transform(perforated_deck("perforated_deck"), x=0, y=0, z=14.05, rx=0, ry=0, rz=0),
    )


def perforated_deck(
    name, w=91.11, d=154.11, h=28.11, rail=3, boss_d=15, floor_t=13, hole_d=4.34, underside_d=60
):
    span_x = w - boss_d
    span_y = d - boss_d
    low = -h / 2
    deck_top = low + floor_t
    plate = s3d.at(s3d.extrude(name, s3d.rect(span_x, span_y, r=boss_d / 2), floor_t), z=low)
    round_under(plate, span_x, span_y, underside_d, h, rail)
    rim = s3d.at(
        s3d.extrude("rim", s3d.rect(span_x, span_y, r=boss_d / 2), h - floor_t), z=deck_top
    )
    s3d.pocket(
        rim, s3d.rect(span_x - 2 * rail, span_y - 2 * rail, r=boss_d / 2), on=rim.face("top")
    )
    bosses = s3d.at(
        s3d.cylinder("boss", boss_d, h - floor_t), on=s3d.grid(2, 2, span_x, span_y), z=deck_top
    )
    s3d.join(plate, rim, bosses)
    s3d.hole(plate, 5, on=s3d.grid(2, 2, span_x, span_y))
    rail_windows(plate, span_x, span_y, rail, deck_top, h / 2)
    perforations(plate)
    s3d.hole(plate, 21.99, depth=8, on=s3d.Frame((0.82, 0.31, deck_top)))
    s3d.hole(plate, 5, cbore=(15, 5), on=s3d.Frame((8.82, 22.86, deck_top)))
    s3d.hole(plate, 5, cbore=(15, 5), on=s3d.Frame((-8.82, -22.86, deck_top)))
    # Independently placed interstitial drillings from the deck drawing.
    small_drills = [
        (29.6, -59.6),
        (30.7, -39.7),
        (30, -23.1),
        (31.4, -8.3),
        (30.7, 5.8),
        (-30.7, -13.4),
        (-30, 3.2),
        (-19.1, -27.1),
        (-14.4, 5.4),
    ]
    s3d.hole(plate, hole_d, on=small_drills)
    return plate


def round_under(ob, sx, sy, diameter, h, t):
    r = diameter / 2
    z = r - h / 2
    cx = sx / 2 - r * 0.75
    cy = sy / 2 - r * 0.75
    strip = s3d.at(s3d.extrude("trim", s3d.rect(r, sy * 2), h, both=True), x=cx + r / 2)
    roller = s3d.at(
        s3d.extrude("radius", s3d.circle(diameter), sy * 2, both=True), rx=90, x=cx, z=z
    )
    s3d.cut(strip, roller)
    image = s3d.transform(s3d.copy(strip), mirror="x")
    s3d.cut(ob, strip, image)
    strip = s3d.at(s3d.extrude("trim", s3d.rect(sx * 2, r), h, both=True), y=cy + r / 2)
    roller = s3d.at(
        s3d.extrude("radius", s3d.circle(diameter), sx * 2, both=True), ry=90, y=cy, z=z
    )
    s3d.cut(strip, roller)
    image = s3d.transform(s3d.copy(strip), mirror="y")
    s3d.cut(ob, strip, image)


def rail_windows(ob, sx, sy, t, bottom, top):
    height = (top - bottom) / 2
    side = s3d.Frame((sx / 2, 0, (top + bottom) / 2), normal=(1, 0, 0))
    s3d.pocket(
        ob, s3d.slot(sy / 2 - t * 3, height), depth=t * 2, on=s3d.grid(2, 1, sy / 2, on=side)
    )
    side = s3d.Frame((-sx / 2, 0, (top + bottom) / 2), normal=(-1, 0, 0))
    s3d.pocket(
        ob, s3d.slot(sy / 2 - t * 3, height), depth=t * 2, on=s3d.grid(2, 1, sy / 2, on=side)
    )
    s3d.pocket(
        ob,
        s3d.slot(sx - t * 10, height),
        depth=t * 2,
        on=s3d.Frame((0, sy / 2, (top + bottom) / 2), normal=(0, 1, 0)),
    )
    s3d.pocket(
        ob,
        s3d.slot(sx - t * 10, height),
        depth=t * 2,
        on=s3d.Frame((0, -sy / 2, (top + bottom) / 2), normal=(0, -1, 0)),
    )


def perforations(ob):
    # Unpatterned bores: measured X, Y and drill diameter in the deck drawing.
    drills = [
        (18.72, -6.44, 10.99),
        (19.45, 6.93, 10.99),
        (-18.18, -4.95, 10.99),
        (-22.39, -17.45, 10.99),
        (15.48, 46.87, 16.82),
        (7.21, -46.63, 16.82),
        (16.45, -25.62, 16.82),
        (-18.78, 50.7, 16.82),
        (20.5, 31.31, 10.26),
        (-0.44, 48.64, 10.26),
        (-21.3, 34.01, 10.26),
        (11.32, 10.57, 4.34),
        (-3.23, 19.55, 4.34),
        (10.19, -60.75, 6.63),
        (6.36, 35.37, 6.63),
        (29.85, -31.26, 7.31),
        (29.3, -1.36, 7.31),
        (9.83, -13.9, 7.56),
        (-0.9, -32.9, 7.56),
        (21.21, 17.85, 8.13),
        (-29.2, 11.79, 8.13),
        (1.36, -15.78, 4.34),
        (-9.61, 42.2, 5.41),
        (20.24, 59.76, 5.55),
        (6.44, -33.86, 5.63),
        (-5.4, 57.96, 6.74),
        (30.54, -50, 6.8),
        (29.69, 12.64, 6.82),
        (-14.77, -62.26, 7.1),
        (3.45, -22.6, 7.15),
        (-22.79, 5.73, 7.17),
        (29.5, 25.8, 7.22),
        (28.63, 38.27, 7.29),
        (28.82, 55.04, 7.5),
        (-29.59, -4.29, 7.59),
        (-30.55, 40.15, 8.59),
        (-2.11, -59.38, 8.63),
        (28.42, -15.42, 8.72),
        (9.36, 60.44, 9.03),
        (-28.97, 24.14, 9.39),
        (-27.68, -60.17, 9.7),
        (-28.04, -28.68, 10.75),
        (22.25, -42.33, 10.94),
        (20.75, -55.44, 12.32),
        (-6.23, 32.41, 13.07),
        (-15.62, 18.5, 16.55),
        (-16.46, -43.42, 24.68),
        (-25.59, 61.38, 3.71),
        (-30.87, 52.77, 4.06),
    ]
    for x, y, dia in drills:
        s3d.hole(ob, dia, on=(x, y))
