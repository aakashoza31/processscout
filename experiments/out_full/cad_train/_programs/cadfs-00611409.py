import sand3d as s3d

PANEL_WIDTH = 425.0
PANEL_HEIGHT = 1900.0
PANEL_THICKNESS = 30.0
RECESS_EDGE = 60.0
RECESS_WIDTH = 305.0
UPPER_RECESS_BOTTOM = 1075.42
UPPER_RECESS_TOP = 1840.0
LOWER_RECESS_BOTTOM = 60.0
LOWER_RECESS_TOP = 995.42
RECESS_DEPTH = 10.0
CENTER_GAP_BOTTOM = LOWER_RECESS_TOP
CENTER_GAP_TOP = UPPER_RECESS_BOTTOM
CENTER_BAND_HEIGHT = CENTER_GAP_TOP - CENTER_GAP_BOTTOM
TAB_WIDTH = 60.0
TAB_HEIGHT = CENTER_BAND_HEIGHT
TAB_THICKNESS = 20.0

panel = s3d.box("Panel", PANEL_WIDTH, PANEL_HEIGHT, PANEL_THICKNESS)
# Source XY bounds are translated to be centred; original coordinates become y relative to panel centre.
s3d.pocket(panel, s3d.rect(RECESS_WIDTH, UPPER_RECESS_TOP - UPPER_RECESS_BOTTOM), RECESS_DEPTH,
           on=s3d.Frame((RECESS_EDGE + RECESS_WIDTH / 2 - PANEL_WIDTH / 2,
                         (UPPER_RECESS_BOTTOM + UPPER_RECESS_TOP) / 2 - PANEL_HEIGHT / 2,
                         PANEL_THICKNESS)))
s3d.pocket(panel, s3d.rect(RECESS_WIDTH, LOWER_RECESS_TOP - LOWER_RECESS_BOTTOM), RECESS_DEPTH,
           on=s3d.Frame((RECESS_EDGE + RECESS_WIDTH / 2 - PANEL_WIDTH / 2,
                         (LOWER_RECESS_BOTTOM + LOWER_RECESS_TOP) / 2 - PANEL_HEIGHT / 2,
                         PANEL_THICKNESS)))
# The reverse-side pockets are modelled from its face, whose normal points down.
s3d.pocket(panel, s3d.rect(RECESS_WIDTH, UPPER_RECESS_TOP - UPPER_RECESS_BOTTOM), RECESS_DEPTH,
           on=s3d.Frame((RECESS_EDGE + RECESS_WIDTH / 2 - PANEL_WIDTH / 2,
                         (UPPER_RECESS_BOTTOM + UPPER_RECESS_TOP) / 2 - PANEL_HEIGHT / 2,
                         0), normal=(0, 0, -1)))
s3d.pocket(panel, s3d.rect(RECESS_WIDTH, LOWER_RECESS_TOP - LOWER_RECESS_BOTTOM), RECESS_DEPTH,
           on=s3d.Frame((RECESS_EDGE + RECESS_WIDTH / 2 - PANEL_WIDTH / 2,
                         (LOWER_RECESS_BOTTOM + LOWER_RECESS_TOP) / 2 - PANEL_HEIGHT / 2,
                         0), normal=(0, 0, -1)))
# Tabs meet and extend outward from the negative-Z face; their union is represented as joined solids.
tabs = s3d.box("LowerEdgeTab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
tabs = s3d.at(tabs,
              x=TAB_WIDTH / 2 - PANEL_WIDTH / 2,
              y=(CENTER_GAP_BOTTOM + TAB_HEIGHT / 2) - PANEL_HEIGHT / 2,
              z=-(TAB_THICKNESS - PANEL_THICKNESS) / 2)
upper_tab = s3d.box("UpperEdgeTab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
upper_tab = s3d.at(upper_tab,
                   x=PANEL_WIDTH - TAB_WIDTH / 2 - PANEL_WIDTH / 2,
                   y=(CENTER_GAP_BOTTOM + TAB_HEIGHT / 2) - PANEL_HEIGHT / 2,
                   z=-(TAB_THICKNESS - PANEL_THICKNESS) / 2)
s3d.join(panel, tabs, upper_tab)
# Set panel base z to zero.