import { useEffect, useState } from 'react';
import './App.css';

interface Patient {
  id: number;
  name: string;
  condition: string;
}

function App() {
  const [patients, setPatients] = useState<Patient[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch('http://localhost:5000/api/patients')
      .then(res => res.json())
      .then(data => {
        setPatients(data);
        setLoading(false);
      })
      .catch(error => {
        console.error('Error:', error);
        setLoading(false);
      });
  }, []);

  if (loading) return <div>Loading patients...</div>;

  return (
    <div style={{ padding: '20px', fontFamily: 'Arial' }}>
      <h1>Healthcare Dashboard</h1>
      <ul style={{ listStyle: 'none', padding: 0 }}>
        {patients.map(patient => (
          <li key={patient.id} style={{ 
            padding: '10px', 
            margin: '10px 0', 
            background: patient.condition === 'Critical' ? '#fee' : '#efe',
            borderRadius: '5px'
          }}>
            <strong>{patient.name}</strong> - <span>{patient.condition}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;
