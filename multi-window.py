import sys
import subprocess
import os

def main():
    # sys.argv는 프로그램을 실행할 때 전달된 인자(파일 경로 등)를 리스트로 받습니다.
    # 사용자가 엑셀 파일을 더블클릭하면, sys.argv[1]에 그 엑셀 파일의 경로가 들어옵니다.
    
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        
        # 엑셀 2007 (Office 12) 기본 설치 경로 확인
        excel_paths = [
            r"C:\Program Files (x86)\Microsoft Office\Office12\EXCEL.EXE",
            r"C:\Program Files\Microsoft Office\Office12\EXCEL.EXE"
        ]
        
        valid_path = None
        for path in excel_paths:
            if os.path.exists(path):
                valid_path = path
                break
                
        if valid_path:
            # 엑셀 실행 파일에 사용자가 클릭한 파일 경로를 던져주어 독립된 새 창(새 프로세스)으로 엽니다.
            try:
                subprocess.Popen([valid_path, file_path])
            except Exception:
                pass # 에러가 나도 사용자에게 알림을 띄우지 않고 조용히 종료합니다.

if __name__ == "__main__":
    main()