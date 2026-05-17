#include <Python.h>
#include <vector>
#include <algorithm>
#include <cmath>
#include <functional>

static PyObject* calculate_metrics(PyObject* self, PyObject* args) {
    PyObject* frame_times_obj;
    
    if (!PyArg_ParseTuple(args, "O", &frame_times_obj)) {
        return NULL;
    }
    
    // Convert Python list to C++ vector
    if (!PyList_Check(frame_times_obj)) {
        PyErr_SetString(PyExc_TypeError, "Expected a list of frame times");
        return NULL;
    }
    
    std::vector<double> frame_times;
    Py_ssize_t size = PyList_Size(frame_times_obj);
    
    for (Py_ssize_t i = 0; i < size; i++) {
        PyObject* item = PyList_GetItem(frame_times_obj, i);
        if (!PyFloat_Check(item) && !PyLong_Check(item)) {
            PyErr_SetString(PyExc_TypeError, "Frame times must be numbers");
            return NULL;
        }
        double value = PyFloat_AsDouble(item);
        if (PyErr_Occurred()) {
            return NULL;
        }
        frame_times.push_back(value);
    }
    
    if (frame_times.empty()) {
        PyErr_SetString(PyExc_ValueError, "Frame times list is empty");
        return NULL;
    }
    
    // Calculate metrics
    // Average frame time
    double sum = 0.0;
    for (double ft : frame_times) {
        sum += ft;
    }
    double avg_frame_time = sum / frame_times.size();
    
    // Average FPS
    double avg_fps = 1000.0 / avg_frame_time;
    
    // Max and min frame time
    double max_frame_time = *std::max_element(frame_times.begin(), frame_times.end());
    double min_frame_time = *std::min_element(frame_times.begin(), frame_times.end());
    
    // Variance
    double variance = 0.0;
    for (double ft : frame_times) {
        variance += (ft - avg_frame_time) * (ft - avg_frame_time);
    }
    variance /= frame_times.size();
    
    // 1% low FPS - find the 1st percentile frame time (slowest 1%)
    std::vector<double> sorted_times = frame_times;
    std::sort(sorted_times.begin(), sorted_times.end(), std::greater<double>());
    
    // Get the 1% slowest frame (1st percentile from the slow end)
    size_t percentile_idx = std::max(size_t(0), size_t(std::ceil(sorted_times.size() * 0.01)) - 1);
    double p1_frame_time = sorted_times[percentile_idx];
    double p1_fps = 1000.0 / p1_frame_time;
    
    // Create and return dictionary with results
    PyObject* result_dict = PyDict_New();
    if (result_dict == NULL) {
        return NULL;
    }
    
    PyDict_SetItemString(result_dict, "avg_frame_time", PyFloat_FromDouble(avg_frame_time));
    PyDict_SetItemString(result_dict, "avg_fps", PyFloat_FromDouble(avg_fps));
    PyDict_SetItemString(result_dict, "max_frame_time", PyFloat_FromDouble(max_frame_time));
    PyDict_SetItemString(result_dict, "min_frame_time", PyFloat_FromDouble(min_frame_time));
    PyDict_SetItemString(result_dict, "p1_fps", PyFloat_FromDouble(p1_fps));
    PyDict_SetItemString(result_dict, "frame_time_variance", PyFloat_FromDouble(variance));
    
    return result_dict;
}

static PyMethodDef MetricsMethods[] = {
    {"calculate_metrics", calculate_metrics, METH_VARARGS, "Calculate frame time metrics"},
    {NULL, NULL, 0, NULL}
};

static struct PyModuleDef metricsmodule = {
    PyModuleDef_HEAD_INIT,
    "_metrics",
    "Fast FPS metrics calculation module",
    -1,
    MetricsMethods
};

PyMODINIT_FUNC
PyInit__metrics(void) {
    return PyModule_Create(&metricsmodule);
}
