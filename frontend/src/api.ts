// Funções que conversam com a API do backend.
// Manter todas as chamadas HTTP aqui deixa os componentes mais simples.

const API_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000'

export type CefrLevel = 'A1' | 'A2' | 'B1' | 'B2' | 'C1' | 'C2'

export interface Student {
  id: number
  name: string
  email: string | null
  phone: string | null
  language: string | null
  level: CefrLevel | null
  goal: string | null
  archived: boolean
  created_at: string
}

export interface StudentCreate {
  name: string
  language?: string
  level?: CefrLevel
}

export async function listStudents(): Promise<Student[]> {
  const response = await fetch(`${API_URL}/students`)
  if (!response.ok) throw new Error('Não foi possível carregar os alunos')
  return response.json()
}

export async function createStudent(data: StudentCreate): Promise<Student> {
  const response = await fetch(`${API_URL}/students`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data),
  })
  if (!response.ok) throw new Error('Não foi possível cadastrar o aluno')
  return response.json()
}
