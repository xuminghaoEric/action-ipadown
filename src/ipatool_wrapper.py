#!/usr/bin/env python3
import json
import subprocess
import os
import sys

def run_ipatool_command(cmd_args):
    """运行 ipatool 命令并返回结果"""
    try:
        result = subprocess.run(
            ['python3', 'ipatool-py/main.py', '--json'] + cmd_args,
            capture_output=True,
            text=True,
            check=True
        )
        return json.loads(result.stdout)
    except subprocess.CalledProcessError as e:
        print(f"Error running ipatool command: {e}")
        print(f"Stderr: {e.stderr}")
        raise
    except json.JSONDecodeError as e:
        print(f"Error parsing ipatool output: {e}")
        raise

def lookup_app(bundle_id=None, app_id=None, country='JP'):
    """查询应用信息"""
    cmd_args = ['lookup', '--get-verid']
    if bundle_id:
        cmd_args.extend(['-b', bundle_id])
    elif app_id:
        cmd_args.extend(['-i', app_id])
    else:
        raise ValueError("Either bundle_id or app_id must be provided")
    cmd_args.extend(['-c', country])
    return run_ipatool_command(cmd_args)

def get_version_history(bundle_id=None, app_id=None, country='JP', service_url='http://127.0.0.1:9000'):
    """获取应用版本历史"""
    if bundle_id:
        # 先查询应用信息，再获取版本历史
        lookup_result = lookup_app(bundle_id=bundle_id, country=country)
        return run_ipatool_command(['historyver', '-s', service_url])
    elif app_id:
        return run_ipatool_command(['historyver', '-s', service_url, '--appId', app_id])
    else:
        raise ValueError("Either bundle_id or app_id must be provided")

def download_app(bundle_id=None, app_id=None, app_ver_id=None, country='JP', output_dir='ipaDown', service_url='http://127.0.0.1:9000'):
    """下载应用"""
    cmd_args = ['download', '-o', output_dir, '-s', service_url]
    if app_ver_id:
        cmd_args.extend(['--appVerId', app_ver_id])
    
    if bundle_id:
        # 先查询应用信息，再下载
        lookup_result = lookup_app(bundle_id=bundle_id, country=country)
        result = run_ipatool_command(cmd_args)
    elif app_id:
        cmd_args.extend(['--appId', app_id])
        result = run_ipatool_command(cmd_args)
    else:
        raise ValueError("Either bundle_id or app_id must be provided")
    
    return result

def split_large_files(input_dir, output_dir, max_size=1879048192):
    """分割大文件"""
    os.makedirs(output_dir, exist_ok=True)
    
    for root, dirs, files in os.walk(input_dir):
        for file in files:
            if file.endswith('.ipa'):
                file_path = os.path.join(root, file)
                file_size = os.path.getsize(file_path)
                
                if file_size > max_size:
                    # 分割大文件
                    split_cmd = [
                        'split',
                        '--bytes', str(max_size),
                        '--suffix-length', '3',
                        '--numeric-suffix',
                        file_path,
                        os.path.join(output_dir, file) + '.'
                    ]
                    subprocess.run(split_cmd, check=True)
                else:
                    # 直接复制小文件
                    import shutil
                    shutil.copy(file_path, output_dir)
