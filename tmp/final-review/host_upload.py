import sys,json,time
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here/'helpers'))
from library_upload import LibraryUploadWorkflow,LibraryFileMaterializer,SignedUrlUploader
class HostTransport:
    def call_tool(self,connector,name,arguments):
        assert connector=='connector_openai_library' and name in ('prepare_uploads','finalize_uploads')
        dest=here/(name+'.request')
        dest.with_suffix('.part').write_text(json.dumps(arguments),encoding='utf8')
        dest.with_suffix('.part').replace(dest)
        reply=here/(name+'.reply')
        for i in range(600):
            if reply.exists():
                data=json.loads(reply.read_text(encoding='utf-8-sig'));reply.unlink();dest.unlink()
                return data
            time.sleep(.5)
        raise RuntimeError('Host transport timeout')
items=json.load(sys.stdin)
print(json.dumps(LibraryUploadWorkflow(HostTransport(),LibraryFileMaterializer(),SignedUrlUploader()).run(items)))

