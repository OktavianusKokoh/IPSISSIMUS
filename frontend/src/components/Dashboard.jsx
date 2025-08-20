import React, { useState, useEffect } from 'react';
import { useAuth } from '../contexts/AuthContext';
import { appsAPI } from '../services/api';
import { Button } from './ui/button';
import { Card, CardContent, CardHeader, CardTitle } from './ui/card';
import { Badge } from './ui/badge';
import { Plus, Settings, Eye, Github, Trash2 } from 'lucide-react';
import { useToast } from '../hooks/use-toast';

const Dashboard = () => {
  const { user, logout } = useAuth();
  const { toast } = useToast();
  const [apps, setApps] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchApps();
  }, []);

  const fetchApps = async () => {
    try {
      const response = await appsAPI.getAll();
      setApps(response.data);
    } catch (error) {
      console.error('Failed to fetch apps:', error);
      toast({
        title: "Error",
        description: "Failed to load your apps",
        variant: "destructive",
      });
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteApp = async (appId, appName) => {
    if (!window.confirm(`Are you sure you want to delete "${appName}"?`)) {
      return;
    }

    try {
      await appsAPI.delete(appId);
      setApps(apps.filter(app => app.id !== appId));
      toast({
        title: "Success",
        description: `${appName} has been deleted`,
      });
    } catch (error) {
      console.error('Failed to delete app:', error);
      toast({
        title: "Error",
        description: "Failed to delete app",
        variant: "destructive",
      });
    }
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'deployed':
        return 'bg-green-500 text-white';
      case 'development':
        return 'bg-yellow-500 text-white';
      case 'paused':
        return 'bg-gray-500 text-white';
      default:
        return 'bg-blue-500 text-white';
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-900 flex items-center justify-center">
        <div className="text-white">Loading your dashboard...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-900 text-white">
      {/* Header */}
      <header className="border-b border-gray-800 p-6">
        <div className="max-w-7xl mx-auto flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold">Dashboard</h1>
            <p className="text-gray-400">Welcome back, {user?.name}</p>
          </div>
          <div className="flex items-center space-x-4">
            <Button
              onClick={() => {/* TODO: Implement create app */}}
              className="bg-white text-black hover:bg-gray-100"
            >
              <Plus className="h-4 w-4 mr-2" />
              Create App
            </Button>
            <Button
              onClick={logout}
              variant="outline"
              className="border-gray-700 text-gray-300 hover:bg-gray-800"
            >
              Logout
            </Button>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto p-6">
        {/* Stats */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <Card className="bg-gray-800 border-gray-700">
            <CardHeader className="pb-3">
              <CardTitle className="text-gray-300 text-sm font-medium">Total Apps</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold text-white">{apps.length}</div>
            </CardContent>
          </Card>
          
          <Card className="bg-gray-800 border-gray-700">
            <CardHeader className="pb-3">
              <CardTitle className="text-gray-300 text-sm font-medium">Deployed</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold text-green-400">
                {apps.filter(app => app.status === 'deployed').length}
              </div>
            </CardContent>
          </Card>
          
          <Card className="bg-gray-800 border-gray-700">
            <CardHeader className="pb-3">
              <CardTitle className="text-gray-300 text-sm font-medium">In Development</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="text-2xl font-bold text-yellow-400">
                {apps.filter(app => app.status === 'development').length}
              </div>
            </CardContent>
          </Card>
        </div>

        {/* Apps Grid */}
        <div className="mb-6">
          <h2 className="text-xl font-semibold mb-4">Your Apps</h2>
          
          {apps.length === 0 ? (
            <Card className="bg-gray-800 border-gray-700">
              <CardContent className="py-12 text-center">
                <div className="text-gray-400 mb-4">No apps created yet</div>
                <Button className="bg-white text-black hover:bg-gray-100">
                  <Plus className="h-4 w-4 mr-2" />
                  Create Your First App
                </Button>
              </CardContent>
            </Card>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {apps.map((app) => (
                <Card key={app.id} className="bg-gray-800 border-gray-700 hover:border-gray-600 transition-colors">
                  <CardHeader>
                    <div className="flex justify-between items-start">
                      <div>
                        <CardTitle className="text-white text-lg">{app.name}</CardTitle>
                        <p className="text-gray-400 text-sm mt-1">{app.category}</p>
                      </div>
                      <Badge className={getStatusColor(app.status)}>
                        {app.status}
                      </Badge>
                    </div>
                  </CardHeader>
                  <CardContent>
                    <p className="text-gray-300 text-sm mb-4 line-clamp-2">
                      {app.description}
                    </p>
                    
                    {app.image_url && (
                      <img
                        src={app.image_url}
                        alt={app.name}
                        className="w-full h-32 object-cover rounded-md mb-4"
                      />
                    )}
                    
                    <div className="flex justify-between items-center">
                      <div className="flex space-x-2">
                        {app.demo_url && (
                          <Button
                            size="sm"
                            variant="outline"
                            onClick={() => window.open(app.demo_url, '_blank')}
                            className="border-gray-600 text-gray-300 hover:bg-gray-700"
                          >
                            <Eye className="h-3 w-3 mr-1" />
                            Demo
                          </Button>
                        )}
                        {app.github_url && (
                          <Button
                            size="sm"
                            variant="outline"
                            onClick={() => window.open(app.github_url, '_blank')}
                            className="border-gray-600 text-gray-300 hover:bg-gray-700"
                          >
                            <Github className="h-3 w-3 mr-1" />
                            Code
                          </Button>
                        )}
                      </div>
                      
                      <div className="flex space-x-1">
                        <Button
                          size="sm"
                          variant="outline"
                          className="border-gray-600 text-gray-300 hover:bg-gray-700"
                        >
                          <Settings className="h-3 w-3" />
                        </Button>
                        <Button
                          size="sm"
                          variant="outline"
                          onClick={() => handleDeleteApp(app.id, app.name)}
                          className="border-red-600 text-red-400 hover:bg-red-900"
                        >
                          <Trash2 className="h-3 w-3" />
                        </Button>
                      </div>
                    </div>
                  </CardContent>
                </Card>
              ))}
            </div>
          )}
        </div>
      </main>
    </div>
  );
};

export default Dashboard;