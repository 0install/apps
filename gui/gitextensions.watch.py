#os=Windows
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
import github

def has_asset(release, prefix):
    return any(asset['name'].startswith(prefix) for asset in release['assets'])

def convert(release):
    version = release['tag_name'].strip('v').replace('RC', 'rc').replace('beta', 'pre')
    return {
        'version': version,
        'stability': 'testing' if 'rc' in version or 'pre' in version else 'stable',
        'released': release['published_at'][0:10],
        'download-url-x64':  next(asset['browser_download_url'] for asset in release['assets'] if str.startswith(asset['name'], 'GitExtensions-x64')),
        'download-url-arm64': next(asset['browser_download_url'] for asset in release['assets'] if str.startswith(asset['name'], 'GitExtensions-arm64')),
    }

releases = [convert(release) for release in github.releases('gitextensions/gitextensions')
    if release['tag_name'].startswith('v7') and not 'alpha' in release['tag_name']
    and has_asset(release, 'GitExtensions-x64') and has_asset(release, 'GitExtensions-arm64')]
