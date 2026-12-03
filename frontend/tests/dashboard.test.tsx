import {beforeEach,describe,expect,it,vi} from 'vitest'
import {fireEvent,render,screen} from '@testing-library/react'
import {Dashboard} from '../src/components/Dashboard'
const project={project_id:'p1',workspace_id:'00000000-0000-0000-0000-000000000001',name:'Demo',description:null,status:'ACTIVE',revision:1,created_at:'2026-01-01T00:00:00Z',updated_at:'2026-01-01T00:00:00Z'}
const asset={asset_id:'a1',project_id:'p1',filename:'sample.wav',media_type:'audio/wav',size_bytes:1644,sha256:'a'.repeat(64),import_state:'READY',metadata_json:{probe_status:'python_wave'},created_at:project.created_at}
const job={job_id:'j1',project_id:'p2',kind:'demo',stage:'QUEUED',status:'QUEUED',progress:0,attempt:0,max_attempts:3,event_cursor:1,error_message:null,error_code:null,created_at:project.created_at,updated_at:project.created_at,started_at:null,finished_at:null}
beforeEach(()=>{vi.restoreAllMocks();vi.spyOn(window,'prompt').mockReturnValue('Renamed');vi.spyOn(window,'confirm').mockReturnValue(true)})
function mockFetch(){return vi.spyOn(globalThis,'fetch').mockImplementation(async(input,init)=>{
 const url=String(input);const method=init?.method??'GET';let body:any;let status=200;let matched=true
 if(url.endsWith('/projects')&&method==='POST'){body={...project,project_id:'p2',name:'New project'};status=201}
 else if(url.endsWith('/projects')&&method==='GET')body=[project]
 else if(url.endsWith('/projects/p1')&&method==='PATCH')body={...project,name:'Renamed'}
 else if(url.endsWith('/projects/p1')&&method==='DELETE')status=204
 else if(url.endsWith('/projects/p1/assets')&&method==='POST'){body=asset;status=201}
 else if(url.endsWith('/projects/p2/jobs')&&method==='POST'){body=job;status=202}
 else if(['/projects/p1/assets','/projects/p1/jobs','/projects/p2/assets','/projects/p2/jobs'].some(path=>url.endsWith(path))&&method==='GET')body=[]
 else matched=false
 if(!matched){status=404;body={detail:`Unhandled test API request: ${method} ${url}`}}
 return new Response(status===204?null:JSON.stringify(body),{status,headers:{'Content-Type':'application/json'}})
})}
describe('Dashboard interactions',()=>{
 it('loads the initial project list using the fetch default GET method',async()=>{
  const fetchSpy=mockFetch();render(<Dashboard/>);await screen.findAllByText('Demo')
  expect(fetchSpy).toHaveBeenCalledWith('/api/v1/projects',{})
  expect(screen.getByRole('heading',{name:'Demo'})).toBeInTheDocument()
 })
 it('creates, edits, deletes projects and queues a worker check',async()=>{
  mockFetch();render(<Dashboard/>);await screen.findAllByText('Demo')
  fireEvent.change(screen.getByLabelText('New project name'),{target:{value:'New project'}});fireEvent.click(screen.getByText('Add'));await screen.findByText('Project created')
  fireEvent.click(screen.getByText('Run worker check'));await screen.findByText('Worker check queued');expect(screen.getByText('Job monitor')).toBeInTheDocument()
  fireEvent.click(screen.getByLabelText('Edit Demo'));await screen.findByText('Project updated');fireEvent.click(screen.getByLabelText('Delete Renamed'));await screen.findByText('Project deleted')
 })
 it('uploads a media asset into the selected project',async()=>{
  mockFetch();render(<Dashboard/>);await screen.findAllByText('Demo');fireEvent.click(screen.getByText('Media'))
  const file=new File([new Uint8Array([1,2,3])],'sample.wav',{type:'audio/wav'});fireEvent.change(screen.getByLabelText('Choose media file'),{target:{files:[file]}})
  await screen.findByText('Media imported');expect(screen.getByText('sample.wav')).toBeInTheDocument()
 })
 it('shows the loading state while the initial project request is pending',()=>{
  vi.spyOn(globalThis,'fetch').mockImplementation(()=>new Promise(()=>{}));render(<Dashboard/>);expect(screen.getByText('Loading projects…')).toBeInTheDocument()
 })
 it('shows the empty state when the API returns no projects',async()=>{
  vi.spyOn(globalThis,'fetch').mockResolvedValue(new Response('[]',{status:200,headers:{'Content-Type':'application/json'}}));render(<Dashboard/>);expect(await screen.findByText('Your workspace is ready')).toBeInTheDocument();expect(screen.getByRole('button',{name:'Create project'})).toBeDisabled()
 })
 it('shows API errors with a readable alert',async()=>{
  vi.spyOn(globalThis,'fetch').mockResolvedValue(new Response(JSON.stringify({detail:'Backend unavailable'}),{status:503}));render(<Dashboard/>);expect(await screen.findByRole('alert')).toHaveTextContent('Backend unavailable')
 })
})
