#!/usr/bin/env python3
import math
import os
import numpy as np
from qt_plot import plot_all_data

def get_input_filenamess():
    for i in os.listdir('input'):
        if i.endswith('.csv'):
            yield os.path.join('input', i)

def get_output_filename_for_input(input_filename):
    name = os.path.basename(input_filename).rsplit('.', 1)[0]
    return os.path.join('output', f'{name}_output.csv')

def load_from_csv(filename):
    # The CSVs have inconsistent delimiters and columns.
    # - handle both ; and , delimiters
    # - search for a set of expected headers and normalise them

    expected_column_aliases = {
        'time': ['timestamp'],
        'velocity': ['barbell velocity','barbell_velocity'],
        'displacement': ['barbell position','barbell_position']
    }

    # Read the first line to determine the delimiter
    with open(filename, 'r') as f:
        first_line = f.readline()
        delimiter = ';' if ';' in first_line else ','

    # Load CSV data into a matrix with headers
    data = np.genfromtxt(filename, delimiter=delimiter, names=True)

    # Normalize column names
    normalized_data = {}
    for standard_name, aliases in expected_column_aliases.items():
        allowable_names = [alias for alias in aliases]
        allowable_names.append(standard_name)

        matched = False

        for allowable_name in allowable_names:
            if allowable_name in data.dtype.names:
                normalized_data[standard_name] = data[allowable_name]
                matched = True
                break

        if not matched:
            raise ValueError(f'Expected column for {standard_name} not found in {filename}. Available columns: {data.dtype.names}')
    
    return normalized_data

def convert_timestamp_to_seconds(timestamps):
    return timestamps / 1000.0 # assuming timestamps are in milliseconds


def find_analysis_window(data):
    # Find the peak displacement over the data, then work backwards until velocity is 0 on either side
    peak_index = np.argmax(data['displacement'])

    # Find start index
    # this is the first index before peak displacement which has velocity > 0
    # velocity might be 0 at the peak, so start looking just before the peak
    i = peak_index - 10
    while True:
        if i > 0 and data['velocity'][i-1] > 0:
            i -= 1
        else:
            break
    start_index = i

    # Find end index
    # Find the first point (after the start) where acceleration goes below -9.81 m/s², or 'G'
    while data['acceleration'][i] > -9.81 and i < len(data['acceleration']) - 1:
        i += 1
    end_index = i

    return start_index, end_index


def write_to_output_csv(output_filename, data, start_index, end_index):
    
    # add a column which is 1 when then index is within the analysis window, else 0
    analysis_window = np.zeros(len(data['time']), dtype=int)
    analysis_window[start_index:end_index + 1] = 1
    data['analysis_window'] = analysis_window

    # convert the dict to a structured array for saving
    structured_array = np.zeros(len(data['time']), dtype=[(key, 'f8') for key in data.keys()])
    for key in data.keys():
        structured_array[key] = data[key]
    np.savetxt(output_filename, structured_array, delimiter=',', header=','.join(structured_array.dtype.names), comments='',
               fmt=['%.3f', '%.10f', '%.10f', '%.10f', '%d'])

def main():

    all_data = []
    os.makedirs('output', exist_ok=True)

    for input_file in get_input_filenamess():

        try:
            output_file = get_output_filename_for_input(input_file)

            data = load_from_csv(input_file)
            data['time'] = convert_timestamp_to_seconds(data['time'])

            # Derive acceleration from velocity
            data['acceleration'] = np.gradient(data['velocity'], data['time'])

            # If you want to smooth acceleration, uncomment this line
            # data['acceleration'] = np.convolve(data['acceleration'], np.ones(5)/5, mode='same')

            start, end = find_analysis_window(data)

            all_data.append({
                "name": os.path.basename(input_file),
                "data": data,
                "start": start,
                "end": end
            })

            write_to_output_csv(output_file, data, start, end)
            
        except Exception as e:
            print(f"ERROR processing {input_file}: {e}")
    
    plot_all_data(all_data)


if __name__ == "__main__":
    main()