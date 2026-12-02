#!/usr/bin/env python3

import dearpygui.dearpygui as dpg
from math import sin, cos
import numpy as np

trajectory_points = {}
trajectory_plot = None


def series_from_dict(series_dict):
    x_data, y_data = [], []
    for k, v in series_dict.items():
        x_data.append(v[0])
        y_data.append(v[1])

    return x_data, y_data


def random_noise(min=-5, max=5, num_points=1000):
    # # Initialize the random generator (pass an integer seed for reproducibility)
    rng = np.random.default_rng()
    # Generate a 1D array of 1,000 noise values (mean=0.0, std_dev=0.5)
    noise = rng.normal(loc=0.0, scale=0.5, size=num_points)

    # Add noise to an existing signal or array
    clean_signal = np.sin(np.linspace(min, max, num_points))
    noisy_signal = clean_signal + noise
    return noisy_signal


def generate_random_trajectory():
    number_of_points = 20
    noisy_signal = random_noise(num_points=number_of_points)
    x_series = []
    y_series = []
    for i, y_val in enumerate(noisy_signal):
        y = y_val
        x = i * (10.0 / number_of_points) + -5.0
        x_series.append(x)
        y_series.append(y)
    return x_series, y_series


def show_velocity(sender):
    global trajectory_plot
    x_data, y_data = series_from_dict(trajectory_points)
    dy_dx = np.gradient(y_data, x_data)

    if not dpg.does_item_exist("velocity"):
        dpg.add_line_series(x_data, dy_dx, parent="y_axis", tag="velocity")
    else:
        dpg.set_value("velocity", [x_data, dy_dx])


def dragging_points():
    global trajectory_plot
    dpg.create_context()

    def print_val(sender):
        _, new_y = dpg.get_value(sender)
        dpg.set_value(sender, (trajectory_points[sender][0], new_y))
        trajectory_points[sender] = (trajectory_points[sender][0], new_y)
        x_data, y_data = series_from_dict(trajectory_points)
        dpg.set_value('trajectory_series', [x_data, y_data])

    x_data, y_data = generate_random_trajectory()

    with dpg.window(label="Tutorial", width=800, height=800):
        dpg.add_button(label="Show Velocity", callback=show_velocity)
        with dpg.plot(label="Drag Lines/Points", height=-1, width=-1, tag="trajectory_plot") as trajectory_plot:
            dpg.add_plot_legend()
            dpg.add_plot_axis(dpg.mvXAxis, label="x")
            dpg.set_axis_limits(dpg.last_item(), -5, 5)
            dpg.add_plot_axis(dpg.mvYAxis, label="y", tag="y_axis")
            dpg.set_axis_limits(dpg.last_item(), -5, 5)

            for i in range(len(x_data)):
                point = dpg.add_drag_point(label="dpoint1", color=[
                    0, 255, 0, 255], default_value=(x_data[i], y_data[i]), callback=print_val, delayed=True)
                trajectory_points[point] = (x_data[i], y_data[i])

            dpg.add_line_series(
                x_data, y_data, parent="y_axis", tag="trajectory_series")

    dpg.create_viewport(title='Custom Title', width=800, height=600)
    dpg.setup_dearpygui()
    dpg.show_viewport()
    dpg.start_dearpygui()
    dpg.destroy_context()


def multiple_y_axes():
    dpg.create_context()

    sindatax = []
    sindatay = []
    for i in range(0, 100):
        sindatax.append(i / 100)
        sindatay.append(0.5 + 0.5 * sin(50 * i / 100))

    with dpg.window(label="Tutorial", width=400, height=400):
        with dpg.plot(label="Multi Axes Plot", height=400, width=-1):
            dpg.add_plot_legend()

            # create x axis
            dpg.add_plot_axis(dpg.mvXAxis, label="x")

            # create y axis 1
            dpg.add_plot_axis(dpg.mvYAxis, label="y1")
            dpg.add_line_series(sindatax, sindatay,
                                label="y1 lines", parent=dpg.last_item())

            # create y axis 2
            dpg.add_plot_axis(dpg.mvYAxis2, label="y2")
            dpg.add_stem_series(sindatax, sindatay,
                                label="y2 stem", parent=dpg.last_item())

            # create y axis 3
            dpg.add_plot_axis(dpg.mvYAxis3, label="y3 scatter")
            dpg.add_scatter_series(
                sindatax, sindatay, label="y3", parent=dpg.last_item())

    dpg.create_viewport(title='Custom Title', width=800, height=600)
    dpg.setup_dearpygui()
    dpg.show_viewport()
    dpg.start_dearpygui()
    dpg.destroy_context()


def series_update():

    dpg.create_context()

    sindatax = []
    sindatay = []
    for i in range(0, 500):
        sindatax.append(i / 1000)
        sindatay.append(0.5 + 0.5 * sin(50 * i / 1000))

    def update_series():

        cosdatax = []
        cosdatay = []
        for i in range(0, 500):
            cosdatax.append(i / 1000)
            cosdatay.append(0.5 + 0.5 * cos(50 * i / 1000))
        dpg.set_value('series_tag', [cosdatax, cosdatay])
        dpg.set_item_label('series_tag', "0.5 + 0.5 * cos(x)")

    with dpg.window(label="Tutorial", tag="win"):
        dpg.add_button(label="Update Series", callback=update_series)
        # create plot
        with dpg.plot(label="Line Series", height=400, width=400):
            # optionally create legend
            dpg.add_plot_legend()

            # REQUIRED: create x and y axes
            dpg.add_plot_axis(dpg.mvXAxis, label="x")
            dpg.add_plot_axis(dpg.mvYAxis, label="y", tag="y_axis")

            # series belong to a y axis
            dpg.add_line_series(
                sindatax, sindatay, label="0.5 + 0.5 * sin(x)", parent="y_axis", tag="series_tag")

    dpg.create_viewport(title='Custom Title', width=800, height=600)
    dpg.setup_dearpygui()
    dpg.show_viewport()
    dpg.start_dearpygui()
    dpg.destroy_context()


def custom_series_test():

    dpg.create_context()
    dpg.create_viewport()
    dpg.setup_dearpygui()

    x_data, y_data = generate_random_trajectory()
    print(x_data, y_data)

    def callback(sender, app_data):
        # _helper_data = app_data[0]
        # transformed_x = app_data[1]
        # transformed_y = app_data[2]
        # # transformed_y1 = app_data[3] # for channel = 3
        # # transformed_y2 = app_data[4] # for channel = 4
        # # transformed_y3 = app_data[5] # for channel = 5
        # # not used in this example
        # mouse_x_plot_space = _helper_data["MouseX_PlotSpace"]
        # # not used in this example
        # mouse_y_plot_space = _helper_data["MouseY_PlotSpace"]
        # mouse_x_pixel_space = _helper_data["MouseX_PixelSpace"]
        # mouse_y_pixel_space = _helper_data["MouseY_PixelSpace"]
        # dpg.delete_item(sender, children_only=True, slot=2)
        # dpg.push_container_stack(sender)
        # dpg.configure_item("demo_custom_series", tooltip=False)
        # for i in range(0, len(transformed_x)):
        #     dpg.draw_text(
        #         (transformed_x[i]+15, transformed_y[i]-15), str(i), size=20)
        #     dpg.draw_circle((transformed_x[i], transformed_y[i]), 15, fill=(
        #         50+i*5, 50+i*50, 0, 255))
        #     if mouse_x_pixel_space < transformed_x[i]+15 and mouse_x_pixel_space > transformed_x[i]-15 and mouse_y_pixel_space > transformed_y[i]-15 and mouse_y_pixel_space < transformed_y[i]+15:
        #         dpg.draw_circle((transformed_x[i], transformed_y[i]), 30)
        #         dpg.configure_item("demo_custom_series", tooltip=True)
        #         dpg.set_value("custom_series_text", "Current Point: " + str(i))
        # dpg.pop_container_stack()
        pass

    with dpg.window(label="Tutorial") as win:
        dpg.add_text("Hover an item for a custom tooltip!")
        with dpg.plot(label="Custom Series", height=400, width=-1):
            dpg.add_plot_legend()
            dpg.add_plot_axis(dpg.mvXAxis, label="x")
            dpg.set_axis_limits(dpg.last_item(), -5, 5)
            dpg.add_plot_axis(dpg.mvYAxis, label="y")
            dpg.set_axis_limits(dpg.last_item(), -5, 5)

            xaxis = dpg.add_plot_axis(dpg.mvXAxis)
            with dpg.plot_axis(dpg.mvYAxis):
                with dpg.custom_series(x_data, y_data, 2, label="Custom Series", callback=callback, tag="demo_custom_series"):
                    for i in range(len(x_data)):
                        dpg.add_drag_point(color=[0, 0, 255, 255], default_value=(
                            x_data[i], y_data[i]))

                    # dpg.add_text("Current Point: ", tag="custom_series_text")
                    # dpg.fit_axis_data(dpg.top_container_stack())

    dpg.set_primary_window(win, True)
    dpg.show_viewport()
    dpg.start_dearpygui()
    dpg.destroy_context()


if __name__ == "__main__":
    dragging_points()
    # custom_series_test()
    # series_update()
    # multiple_y_axes()
