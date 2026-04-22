#!/usr/bin/env python3
import argparse
import json
import os
from ipatool_wrapper import lookup_app, get_version_history, download_app, split_large_files

def main():
    parser = argparse.ArgumentParser(description='IPATool Operations Wrapper')
    parser.add_argument('operation', choices=['lookup', 'historyver', 'download', 'historyver_id', 'download_id'],
                        help='Operation to perform')
    parser.add_argument('--bundle-id', dest='bundle_id', help='AppStore Bundle-ID')
    parser.add_argument('--app-id', dest='app_id', help='App Id Number')
    parser.add_argument('--country', default='JP', help='AppStore Country (default: JP)')
    parser.add_argument('--app-ver-id', dest='app_ver_id', help='App Version Id Number')
    parser.add_argument('--output-dir', default='ipaDown', help='Output directory for downloaded files')
    parser.add_argument('--service-url', default='http://127.0.0.1:9000', help='iTunes Header Service URL')
    
    args = parser.parse_args()
    
    try:
        if args.operation == 'lookup':
            result = lookup_app(bundle_id=args.bundle_id, app_id=args.app_id, country=args.country)
            print(json.dumps(result, indent=2, ensure_ascii=False))
        
        elif args.operation == 'historyver':
            result = get_version_history(bundle_id=args.bundle_id, country=args.country, service_url=args.service_url)
            print(json.dumps(result, indent=2, ensure_ascii=False))
        
        elif args.operation == 'historyver_id':
            result = get_version_history(app_id=args.app_id, service_url=args.service_url)
            print(json.dumps(result, indent=2, ensure_ascii=False))
        
        elif args.operation == 'download':
            result = download_app(
                bundle_id=args.bundle_id, 
                app_ver_id=args.app_ver_id, 
                country=args.country, 
                output_dir=args.output_dir, 
                service_url=args.service_url
            )
            print(json.dumps(result, indent=2, ensure_ascii=False))
        
        elif args.operation == 'download_id':
            result = download_app(
                app_id=args.app_id, 
                app_ver_id=args.app_ver_id, 
                output_dir=args.output_dir, 
                service_url=args.service_url
            )
            print(json.dumps(result, indent=2, ensure_ascii=False))
        
    except Exception as e:
        print(f"Error: {e}")
        exit(1)

if __name__ == '__main__':
    main()
