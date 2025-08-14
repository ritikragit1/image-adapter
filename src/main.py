
# src/main.py
import argparse
from .pipeline import process_path_to_path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--infile', required=True, help='input image path')
    parser.add_argument('--out_w', type=int, required=True)
    parser.add_argument('--out_h', type=int, required=True)
    parser.add_argument('--out', required=True, help='output image path')
    args = parser.parse_args()
    print(f'Processing {args.infile} -> {args.out} ({args.out_w}x{args.out_h})')
    outpath = process_path_to_path(args.infile, args.out_w, args.out_h, args.out)
    print('Saved', outpath)

if __name__ == '__main__':
    main()
