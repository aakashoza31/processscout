import sand3d as s3d

X_LEFT = -165.58
X_RIGHT = 134.42
Y_BOTTOM = -221.13
Y_TOP = 178.87
DEPTH = 19

outer_width = X_RIGHT - X_LEFT
upper_inset = -155.08 - X_LEFT
lower_inset = -145.58 - X_LEFT
top_margin = Y_TOP - 168.87
upper_opening_bottom = 122.87
lower_opening_top = 112.87
bottom_margin = -199.13 - Y_BOTTOM
middle_bar_height = upper_opening_bottom - lower_opening_top
lower_side_height = lower_opening_top - Y_BOTTOM
upper_side_height = Y_TOP - upper_opening_bottom
right_side_width = X_RIGHT - 114.42
x_mid = (X_LEFT + X_RIGHT) / 2
y_mid = (Y_BOTTOM + Y_TOP) / 2

bottom_rail = s3d.at(s3d.box("bottom_rail", outer_width, bottom_margin, DEPTH), x=0, y=Y_BOTTOM + bottom_margin / 2 - y_mid)
left_lower_rail = s3d.at(s3d.box("left_lower_rail", lower_inset, lower_side_height, DEPTH), x=X_LEFT + lower_inset / 2 - x_mid, y=Y_BOTTOM + lower_side_height / 2 - y_mid)
right_lower_rail = s3d.at(s3d.box("right_lower_rail", right_side_width, lower_side_height, DEPTH), x=X_RIGHT - right_side_width / 2 - x_mid, y=Y_BOTTOM + lower_side_height / 2 - y_mid)
middle_rail = s3d.at(s3d.box("middle_rail", outer_width, middle_bar_height, DEPTH), x=0, y=lower_opening_top + middle_bar_height / 2 - y_mid)
left_upper_rail = s3d.at(s3d.box("left_upper_rail", upper_inset, upper_side_height, DEPTH), x=X_LEFT + upper_inset / 2 - x_mid, y=upper_opening_bottom + upper_side_height / 2 - y_mid)
right_upper_rail = s3d.at(s3d.box("right_upper_rail", right_side_width, upper_side_height, DEPTH), x=X_RIGHT - right_side_width / 2 - x_mid, y=upper_opening_bottom + upper_side_height / 2 - y_mid)
top_rail = s3d.at(s3d.box("top_rail", outer_width, top_margin, DEPTH), x=0, y=Y_TOP - top_margin / 2 - y_mid)

s3d.join(bottom_rail, left_lower_rail, right_lower_rail, middle_rail, left_upper_rail, right_upper_rail, top_rail)