import os
import subprocess

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_file_path = os.path.commonpath([working_dir_abs, target_file_path]) == working_dir_abs


        if not valid_target_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_file_path]
        if args:
            command.extend(args)

        completed_process = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout=30,)

        result_parts = []        
        if completed_process.returncode != 0:
            result_parts.append(f'Process exited with code {completed_process.returncode}')

        stdout = completed_process.stdout or ""
        stderr = completed_process.stderr or ""

        if not stdout and not stderr:
            result_parts.append("No output produced")
        else:
            if stdout:
                result_parts.append("STDOUT:" + stdout)
            if stderr:
                result_parts.append("STDERR:" + stderr)

        return "\n".join(result_parts)
        

    except Exception as e:
        return f"Error: executing Python file: {e}"